A PyTorch model that plays game "2048". Max tile reached - 1024, average game score - 10000.

System requirements:
* Linux or MacOS (Windows support not guaranteed)
* g++ supporting C++ 11 or higher
* Python 3.10+

The following instruction may not work in in-app terminal (VSCode, PyCharm)

To see the model in action you need to do this:
```
1. git clone https://github.com/otvintadkt/ML2048
2. cd ML2048
3. python3 -m venv .venv
4. source .venv/bin/activate
5. pip install -r requirements.txt
6. g++ -O3 -Wall -shared -std=c++11 -fPIC $(python3 -m pybind11 --includes) ./cpp_game/table.cpp -o cpp_2048$(python3-config --extension-suffix)
7. python3 -m Model.visualise_network_game
```
You can change game speed in the code.
