import os
from flask import Flask, request, render_template, redirect, url_for
import boto3
from botocore.config import Config
from urllib.parse import quote_plus

app = Flask(__name__)

# S3 configuration - we assume the instance role provides credentials
S3_BUCKET = os.environ.get('S3_BUCKET', 'my-image-upload-bucket')  # replace with your bucket name or use env variable

# Create a boto3 S3 client
s3 = boto3.client('s3', config=Config(signature_version='s3v4'))

@app.route('/')
def index():
  # List objects in the S3 bucket
  resp = s3.list_objects_v2(Bucket=S3_BUCKET)
  images = []

  if 'Contents' in resp:
      for obj in resp['Contents']:
          images.append(obj['Key'])

  return render_template('index.html', images=images)

@app.route('/upload', methods=['POST'])
def upload_image():
  if 'image' not in request.files:
      return "No file part", 400
  
  file = request.files['image']
  if file.filename == '':
      return "No selected file", 400

  # Upload the file to S3
  s3.upload_fileobj(file, S3_BUCKET, file.filename)

  return redirect(url_for('index'))

@app.route('/uploads/<filename>')
def uploaded_file(filename):
  # Generate a presigned URL to access the image
  presigned_url = s3.generate_presigned_url(
      'get_object',
      Params={'Bucket': S3_BUCKET, 'Key': filename},
      ExpiresIn=3600
  )

  return redirect(presigned_url)

if __name__ == "__main__":
  # Run on 0.0.0.0 so it can be accessed externally
  app.run(host="0.0.0.0", port=5000, debug=True)
