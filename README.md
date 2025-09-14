# AI Animal Species Predictor

A machine learning-based web application that predicts animal species from uploaded images.

## Features

- Image upload functionality
- Machine learning model for animal species prediction
- User-friendly web interface
- Support for multiple animal species

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/chrismelvinjoe/AI-Animal-Species-Predictor.git
   cd AI-Animal-Species-Predictor
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. Run the Flask application:
   ```bash
   python app/app.py
   ```

2. Open your web browser and navigate to `http://localhost:5000`

3. Upload an image of an animal to get the species prediction

## Project Structure

- `app/` - Contains the Flask application code
  - `static/` - Static files (CSS, JavaScript, uploaded images)
  - `templates/` - HTML templates
- `dataset/` - Training and testing dataset (not included in the repository)
- `static/` - Additional static files

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
