# PrivatePrint

A local Wi-Fi printing prototype built for privacy at print shops—no WhatsApp number sharing, no mobile data needed, and no leftover files on the shopkeeper's device.

Author: Sakshi Singh (B.Tech 2nd Year, Electronics & VLSI Design)

## Why I built this
When you print something at a local shop, you usually send it on WhatsApp or email. That means giving a stranger your phone number, using mobile data, and trusting that they delete your file later. During rush hour, shops also end up juggling dozens of chats and mixing up orders.

## How it works
1. Connect to the shop's local Wi-Fi and scan a QR code.
2. A simple web page opens in the browser—upload a photo, pick the number of copies, and choose Colour or B&W.
3. You get a token number and see the price.
4. The shopkeeper's dashboard only shows the token, copies, print type, and price—no image preview.
5. Files are kept strictly in RAM (not saved to disk) and deleted as soon as the job is marked printed, or automatically after 10 minutes if unprinted.

## Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python (Flask)
- Target print spooling: CUPS (simulated in this laptop prototype)

## Project Structure
PrivatePrint/
├── app.py                  # Flask server & in-memory job queue
└── templates/
    ├── index.html          # User upload and status page
    └── dashboard.html      # Metadata-only shopkeeper dashboard + QR code

## Running it locally
1. Install Flask:
   pip install flask
2. Run the server:
   python app.py
3. Open the shopkeeper dashboard on your laptop:
   http://localhost:5000/dashboard
4. Open the user page on a phone connected to the same Wi-Fi/hotspot using the IP address printed in your terminal (e.g., http://10.65.216.6:5000).

## Limitations & Next Steps
- This protects digital privacy, but it can't stop someone from photocopying a physical page after it's printed.
- Planned updates: PDF support, encryption, and moving the prototype to a Raspberry Pi with status LEDs and a small display.
