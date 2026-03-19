from flask import Flask, request, render_template, jsonify, send_file
import os
import uuid
import io

app = Flask(__name__)

# Max file size = 500MB
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024

UPLOAD_FOLDER = 'uploads'
RESULTS_FOLDER = 'results'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULTS_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search', methods=['POST'])
def search():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['file']
    keyword = request.form.get('keyword', '').strip()

    if not keyword:
        return jsonify({'error': 'No search keyword provided'}), 400

    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    # Read file content — handle large files line by line
    matched_lines = []
    total_lines = 0

    try:
        # Stream-read the file line by line (handles very large files)
        for raw_line in file.stream:
            try:
                line = raw_line.decode('utf-8', errors='ignore').rstrip('\n').rstrip('\r')
            except Exception:
                continue
            total_lines += 1
            if keyword.lower() in line.lower():
                matched_lines.append({'line_num': total_lines, 'text': line})
    except Exception as e:
        return jsonify({'error': f'Error reading file: {str(e)}'}), 500

    # Save results to a temp .txt file for download
    result_id = str(uuid.uuid4())
    result_path = os.path.join(RESULTS_FOLDER, f'{result_id}.txt')

    with open(result_path, 'w', encoding='utf-8') as f:
        for item in matched_lines:
            f.write(item['text'] + '\n')

    return jsonify({
        'total_lines': total_lines,
        'matched_count': len(matched_lines),
        'skipped_count': total_lines - len(matched_lines),
        'lines': matched_lines[:500],        # Send first 500 to display
        'has_more': len(matched_lines) > 500,
        'result_id': result_id,
        'keyword': keyword
    })

@app.route('/download/<result_id>')
def download(result_id):
    # Security: only allow valid uuid filenames
    safe_id = ''.join(c for c in result_id if c.isalnum() or c == '-')
    path = os.path.join(RESULTS_FOLDER, f'{safe_id}.txt')
    if not os.path.exists(path):
        return 'File not found', 404
    keyword = request.args.get('keyword', 'results')
    safe_keyword = ''.join(c for c in keyword if c.isalnum() or c in '-_')
    return send_file(
        path,
        as_attachment=True,
        download_name=f'found_{safe_keyword}.txt',
        mimetype='text/plain'
    )

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
