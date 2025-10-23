# Gymder

A privacy-focused fitness activity platform that connects users for group and individual fitness activities without collecting personal information.

## 🛡️ Privacy-First Design

Gymder is built with privacy as a core principle. We do not collect, store, or process any personal information including:
- Names
- Email addresses
- Physical addresses
- Contact information
- Professional details

Users are identified only by anonymous identifiers, ensuring complete privacy protection.

## ✨ Features

### Core Functionality
- **Anonymous User System**: Users are identified only by unique identifiers
- **Activity Management**: Create and join fitness activities
- **Group Activities**: Organize group fitness sessions with attendance limits
- **Individual Activities**: Personal fitness tracking
- **Tag System**: Categorize activities with hashtags
- **Request System**: Join activities with approval workflows

### Activity Types
- **Individual Activities**: Personal fitness sessions
- **Group Activities**: Shared fitness experiences with pricing and attendee limits
- **Public/Private**: Control visibility of activities
- **Approval System**: Optional approval required for joining activities

## 🚀 Quick Start

### Prerequisites
- Python 3.7+
- Node.js 12+
- PostgreSQL (recommended) or SQLite

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd gymder
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Install Node.js dependencies**
   ```bash
   npm install
   ```

4. **Set up environment variables**
   ```bash
   cp settings/development.py.example settings/development.py
   # Edit settings/development.py with your configuration
   ```

5. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Build frontend assets**
   ```bash
   npm run build
   ```

8. **Start the development server**
   ```bash
   python manage.py runserver
   ```

## 🏗️ Architecture

### Backend (Django)
- **Django REST Framework**: API endpoints
- **Custom User Model**: Anonymous identifier-based authentication
- **Activity Management**: Core business logic
- **Group System**: User group management
- **Tag System**: Activity categorization

### Frontend (React)
- **React Components**: Interactive user interface
- **Materialize CSS**: Modern, responsive design
- **Webpack**: Asset bundling and optimization

### Database Schema
- **Users**: Anonymous identifiers only
- **Activities**: Core activity data without location information
- **Groups**: User group management
- **Tags**: Activity categorization system
- **Requests**: Activity participation system

## 📁 Project Structure

```
gymder/
├── apps/
│   ├── activities/          # Activity management
│   ├── api/                 # REST API endpoints
│   ├── communication/       # User communication
│   ├── groups/             # Group management
│   ├── mobile/             # Mobile API endpoints
│   ├── pages/              # Page views
│   ├── users/              # User management
│   └── utils/              # Shared utilities
├── core/                   # Django core configuration
├── settings/               # Environment-specific settings
├── src/                    # Frontend React components
├── static/                 # Static assets
├── templates/              # HTML templates
└── docs/                   # Documentation
```

## 🔧 Configuration

### Environment Settings
- **Development**: `settings/development.py`
- **Production**: `settings/production.py`
- **Remote**: `settings/remote.py`

### Key Settings
- `SECRET_KEY`: Django secret key
- `DEBUG`: Debug mode (False in production)
- `DATABASE_URL`: Database connection string
- `ALLOWED_HOSTS`: Allowed hostnames

## 🚀 Deployment

### Production Deployment
1. Set `DEBUG = False` in production settings
2. Configure proper database (PostgreSQL recommended)
3. Set up static file serving
4. Configure web server (Nginx + Gunicorn)
5. Set up SSL certificates
6. Configure environment variables

### Docker Deployment
```bash
docker build -t gymder .
docker run -p 8000:8000 gymder
```

## 🧪 Testing

Run the test suite:
```bash
python manage.py test
```

Run frontend tests:
```bash
npm test
```

## 📊 API Documentation

### Authentication
- **Login**: `POST /api/auth/login/`
- **Register**: `POST /api/auth/register/`
- **Logout**: `POST /api/auth/logout/`

### Activities
- **List Activities**: `GET /api/activities/`
- **Create Activity**: `POST /api/activities/`
- **Activity Details**: `GET /api/activities/{id}/`
- **Join Activity**: `POST /api/activities/{id}/join/`

### Groups
- **List Groups**: `GET /api/groups/`
- **Create Group**: `POST /api/groups/`
- **Group Details**: `GET /api/groups/{id}/`

## 🔒 Privacy & Security

### Data Protection
- No personal information collection
- Anonymous user identification
- No location tracking
- No contact information storage
- GDPR compliant by design

### Security Features
- CSRF protection
- SQL injection prevention
- XSS protection
- Secure authentication
- Input validation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 for Python code
- Use meaningful commit messages
- Write tests for new features
- Update documentation as needed

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

For support and questions:
- Create an issue in the repository
- Check the documentation in `/docs/`
- Review the API documentation

## 🔄 Changelog

### Version 2.0.0 - Privacy Update
- Removed all personal information collection
- Implemented anonymous user system
- Removed address and location tracking
- Enhanced privacy protection

### Version 1.0.0 - Initial Release
- Basic activity management
- User authentication
- Group functionality
- Tag system

---

**Built with ❤️ and privacy in mind**