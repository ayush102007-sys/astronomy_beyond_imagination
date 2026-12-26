import os
import resend

resend.api_key = os.getenv("RESEND_API_KEY")

def send_welcome_email(name, email, user_id):

    params = {
        "from": os.getenv("EMAIL_FROM"),
        "to": [email],
        "subject": "Welcome to Astronomy Beyond Imagination!",
        "html": f"""
            <h2>Welcome, {name}!</h2>

            <p>Thank you for joining <strong>Astronomy Beyond Imagination</strong>.</p>

            <p>We're delighted to have you in our community of curious stargazers.
            Explore the universe, discover remarkable celestial objects,
            and stay informed about upcoming astronomical events.</p>

            <p>We look forward to exploring the cosmos with you!</p>
            
            <p>Your Astro_ID is : {user_id}</p>

            <p>Warm regards,<br>
            <strong>The Astronomy Beyond Imagination Team</strong></p>
        """
    }

    return resend.Emails.send(params)