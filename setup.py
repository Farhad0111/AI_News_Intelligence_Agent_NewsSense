"""
Setup script for NewsSense - AI News Intelligence Agent
"""
import os
import sys
import subprocess
from pathlib import Path

def print_banner():
    """Print the NewsSense banner"""
    banner = """
    ╔════════════════════════════════════════════════════════════╗
    ║                    🧠 NewsSense Setup                      ║
    ║              AI News Intelligence Agent                    ║
    ╚════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python_version():
    """Check if Python version is compatible"""
    print("🐍 Checking Python version...")
    
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required.")
        print(f"   Current version: {sys.version}")
        return False
    
    print(f"✅ Python {sys.version.split()[0]} is compatible")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def setup_environment():
    """Setup environment variables"""
    print("\n🔧 Setting up environment...")
    
    env_file = Path(".env")
    if env_file.exists():
        print("✅ .env file already exists")
        
        # Check if OpenAI API key is set
        with open(env_file, 'r') as f:
            env_content = f.read()
            
        if "OPENAI_API_KEY=your_openai_api_key_here" in env_content:
            print("⚠️  Please update your OpenAI API key in the .env file")
            print("   Edit the line: OPENAI_API_KEY=your_openai_api_key_here")
        else:
            print("✅ OpenAI API key appears to be configured")
    else:
        print("❌ .env file not found")
        return False
    
    return True

def create_data_directory():
    """Create data directory for vector database"""
    print("\n📁 Creating data directory...")
    
    data_dir = Path("data")
    vector_db_dir = data_dir / "vector_db"
    
    try:
        vector_db_dir.mkdir(parents=True, exist_ok=True)
        print("✅ Data directory created")
        return True
    except Exception as e:
        print(f"❌ Failed to create data directory: {e}")
        return False

def test_imports():
    """Test if all required modules can be imported"""
    print("\n🧪 Testing imports...")
    
    required_modules = [
        "streamlit",
        "openai", 
        "pydantic",
        "requests",
        "dotenv",
        "newsapi",
        "chromadb",
        "sentence_transformers",
        "logfire"
    ]
    
    failed_imports = []
    
    for module in required_modules:
        try:
            if module == "newsapi":
                __import__("newsapi.newsapi_client")
            elif module == "dotenv":
                __import__("dotenv")
            else:
                __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module}")
            failed_imports.append(module)
    
    if failed_imports:
        print(f"\n⚠️  Failed to import: {', '.join(failed_imports)}")
        print("   Try running: pip install -r requirements.txt")
        return False
    
    print("✅ All imports successful")
    return True

def display_next_steps():
    """Display next steps for the user"""
    print("\n" + "="*60)
    print("🎉 Setup completed successfully!")
    print("="*60)
    
    print("\n📝 Next Steps:")
    print("1. Make sure your OpenAI API key is set in the .env file")
    print("2. Run the application:")
    print("   streamlit run app.py")
    print("3. Open your browser to: http://localhost:8501")
    
    print("\n🔧 Configuration:")
    print("• NewsAPI key: Already configured")
    print("• Tavily API key: Already configured") 
    print("• Logfire token: Already configured")
    print("• OpenAI API key: Please add your own")
    
    print("\n💡 Tips:")
    print("• The app will work with mock data if APIs are not configured")
    print("• Check the README.md for detailed usage instructions")
    print("• Use the sidebar to navigate between different features")
    
    print("\n🆘 Need help?")
    print("• Check README.md for troubleshooting")
    print("• All agents have fallback mock data for testing")

def main():
    """Main setup function"""
    print_banner()
    
    success = True
    
    # Check Python version
    if not check_python_version():
        success = False
    
    # Install dependencies
    if success and not install_dependencies():
        success = False
    
    # Setup environment
    if success and not setup_environment():
        success = False
    
    # Create data directory
    if success and not create_data_directory():
        success = False
    
    # Test imports
    if success and not test_imports():
        success = False
    
    if success:
        display_next_steps()
    else:
        print("\n❌ Setup failed. Please check the errors above.")
        print("💡 Try installing dependencies manually:")
        print("   pip install -r requirements.txt")

if __name__ == "__main__":
    main()
