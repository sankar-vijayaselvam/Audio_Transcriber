python3.10 -m venv venv
echo "virtual env created using python3.10"

source venv/bin/activate
echo "virtual env activated"

pip install --upgrade pip
echo "pip updated..."

pip install -r requirements.txt
echo "installing the dependencies mentioned in requirements.txt file"