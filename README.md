# huggingface-docker-model/huggingface-docker-model/README.md

# Hugging Face Docker Model

This project demonstrates how to dockerize a trained model from Hugging Face and serve it using a web application.

## Project Structure

```
huggingface-docker-model
├── src
│   ├── app.py          # Main application script
│   └── model_utils.py  # Utility functions for model loading and preprocessing
├── requirements.txt    # Python dependencies
├── Dockerfile          # Docker image instructions
└── README.md           # Project documentation
```

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd huggingface-docker-model
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Build the Docker image:
   ```
   docker build -t huggingface-docker-model .
   ```

4. Run the Docker container:
   ```
   docker run -p 5000:5000 huggingface-docker-model
   ```

## Usage

Once the application is running, you can send requests to the server to get predictions from the model. Use tools like `curl` or Postman to interact with the API.

## License

This project is licensed under the MIT License.