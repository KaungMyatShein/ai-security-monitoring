from security import *
import json
if __name__ == "__main__":
    print(json.dumps(detect(DEMO), indent=2))
