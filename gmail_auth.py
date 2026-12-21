from pathlib import Path
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

def main():
    credentials_file = Path(__file__).with_name("credentials.json")
    flow = InstalledAppFlow.from_client_secrets_file(
        str(credentials_file), SCOPES
    )
    creds = flow.run_local_server(port=0)

    Path(__file__).with_name("token.json").write_text(
        creds.to_json(), encoding="utf-8"
    )
    print("GMAIL OAUTH AUTHENTICATION SUCCESS")

if __name__ == "__main__":
    main()
