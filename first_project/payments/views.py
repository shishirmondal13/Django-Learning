from django.shortcuts import render
from django.http import HttpResponse

def django(request):
    return HttpResponse("""
        <html>
        <head>
            <title>My Django Website</title>
            <style>
                body {
                    margin: 0;
                    height: 100vh;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #141e30, #243b55);
                    color: white;
                    text-align: center;
                }

                .container {
                    padding: 50px;
                    border-radius: 20px;
                    background: rgba(255,255,255,0.1);
                    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
                }

                h1 {
                    font-size: 45px;
                    color: #00e5ff;
                }

                p {
                    font-size: 18px;
                    color: #ddd;
                }

                button {
                    padding: 12px 25px;
                    border: none;
                    border-radius: 25px;
                    background: #00e5ff;
                    cursor: pointer;
                    font-size: 16px;
                    font-weight: bold;
                }

                button:hover {
                    background: white;
                }
            </style>
        </head>

        <body>
            <div class="container">
                <h1>Welcome to My Django World!</h1>
                <p>Building Something Amazing with Python & Django.</p>
                <button onclick="alert('Django is Working Successfully!')">
                    Get Started
                </button>
            </div>
        </body>
        </html>
    """)