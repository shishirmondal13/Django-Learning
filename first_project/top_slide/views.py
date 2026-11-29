from django.http import HttpResponse

def home(request):
    return HttpResponse("""
    <html>
    <head>
        <title>My Store</title>
        <style>
            body {
                font-family: Arial;
                text-align: center;
                background: #f0f4f8;
                padding-top: 100px;
            }
            h1 { color: #123456; }
            a {
                display: inline-block;
                padding: 15px 30px;
                margin: 15px;
                background: #123456;
                color: white;
                text-decoration: none;
                border-radius: 8px;
            }
        </style>
    </head>
    <body>
        <h1>Welcome to My Store</h1>
        <p>Choose a page to continue</p>
        <a href="/payments/">Payment</a>
        <a href="/products/">Products</a>
    </body>
    </html>
    """)
