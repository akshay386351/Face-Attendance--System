# AI Face Attendance System

An AI-powered Face Attendance System that automatically recognises registered students using facial recognition and marks their attendance in real time. The system uses DeepFace with the FaceNet512 model for face recognition, Flask for the web application, MySQL for attendance data management, and Amazon S3 for secure cloud storage of attendance reports.

## 🚀 Features

- AI-based face recognition using DeepFace and FaceNet512
- Real-time face detection using OpenCV
- Automatic attendance marking
- Student registration and face image capture
- Prevention of duplicate attendance marking
- MySQL database integration
- Attendance history management
- Excel attendance report generation
- PDF attendance report generation
- AWS S3 integration for cloud report storage
- Admin dashboard
- Face dataset training and embedding generation
- Flask-based web interface
- Session-based authentication

## 🛠️ Technologies Used

### Programming Language
- Python

### Frontend
- HTML
- CSS
- JavaScript
- Jinja2 Templates

### Backend
- Flask
- Python

### Artificial Intelligence & Computer Vision
- DeepFace
- FaceNet512
- OpenCV
- Facial Embeddings

### Database
- MySQL

### Cloud Services
- Amazon Web Services (AWS)
- Amazon S3
- Boto3
- AWS IAM

### Development Tools
- Visual Studio Code
- Git
- GitHub

## 🏗️ System Architecture

```text
                    ┌──────────────────────┐
                    │       Admin/User     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Flask Web App      │
                    │      Dashboard       │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
       ┌─────────────┐  ┌─────────────┐  ┌─────────────┐
       │   OpenCV    │  │  DeepFace   │  │    MySQL    │
       │ Face Capture│  │  FaceNet512 │  │   Database  │
       └──────┬──────┘  └──────┬──────┘  └──────┬──────┘
              │                │                │
              └────────────────┼────────────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ Attendance Reports   │
                    │      PDF / Excel     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │      AWS S3 Bucket   │
                    │   Cloud Report Store │
                    └──────────────────────┘
