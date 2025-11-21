import webbrowser
import subprocess
import platform
import os

def check_default_email_client():
    """Check what the default email client is on different operating systems"""
    system = platform.system()
    
    print(f"Operating System: {system}")
    
    if system == "Darwin":  # macOS
        try:
            # Check default email client on macOS
            result = subprocess.run([' duti', '-x', 'mailto'], capture_output=True, text=True, shell=True)
            if result.returncode == 0:
                print(f"Default email client: {result.stdout.strip()}")
            else:
                print("Could not determine default email client")
        except Exception as e:
            print(f"Error checking default email client: {e}")
            
    elif system == "Windows":
        try:
            # Check default email client on Windows
            import winreg
            with winreg.OpenKey(winreg.HKEY_CLASSES_ROOT, r"mailto\shell\open\command") as key:
                mailto_handler = winreg.QueryValue(key, "")
                print(f"Default email client: {mailto_handler}")
        except Exception as e:
            print(f"Error checking default email client: {e}")
            
    else:  # Linux and others
        print("Default email client checking not implemented for this OS")

def test_mailto_link():
    """Test if mailto links work"""
    test_email = "test@example.com"
    test_subject = "Test Email"
    test_body = "This is a test email body."
    
    # Create a simple mailto link
    mailto_link = f"mailto:{test_email}?subject={test_subject}&body={test_body}"
    
    print(f"\nTesting mailto link: {mailto_link}")
    print("Attempting to open default email client...")
    
    try:
        webbrowser.open(mailto_link)
        print("Successfully opened mailto link. Check if your email client opened.")
    except Exception as e:
        print(f"Error opening mailto link: {e}")

def check_outlook_installation():
    """Check if Outlook is installed"""
    system = platform.system()
    
    if system == "Darwin":  # macOS
        outlook_paths = [
            "/Applications/Microsoft Outlook.app",
            "/Applications/Microsoft Office/Microsoft Outlook.app"
        ]
        
        for path in outlook_paths:
            if os.path.exists(path):
                print(f"Outlook found at: {path}")
                return True
                
        print("Outlook not found in standard locations")
        return False
        
    elif system == "Windows":
        try:
            import winreg
            outlook_keys = [
                r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\OUTLOOK.EXE",
                r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\App Paths\OUTLOOK.EXE"
            ]
            
            for key in outlook_keys:
                try:
                    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key) as reg_key:
                        outlook_path = winreg.QueryValue(reg_key, "")
                        if os.path.exists(outlook_path):
                            print(f"Outlook found at: {outlook_path}")
                            return True
                except:
                    continue
                    
            print("Outlook not found in registry")
            return False
        except Exception as e:
            print(f"Error checking Outlook installation: {e}")
            return False
            
    else:
        print("Outlook installation checking not implemented for this OS")
        return False

if __name__ == "__main__":
    print("=== Email Client Diagnostic ===")
    
    check_default_email_client()
    check_outlook_installation()
    test_mailto_link()
    
    print("\n=== Recommendations ===")
    print("1. Make sure Outlook is installed on your system")
    print("2. Set Outlook as your default email client in system settings")
    print("3. If using macOS, check System Preferences > General > Default web browser")
    print("   and Mail > Preferences > General > Default email reader")
    print("4. If using Windows, check Settings > Apps > Default apps > Email")