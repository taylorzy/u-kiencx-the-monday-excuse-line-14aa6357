from pathlib import Path
import sys

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))

if __name__ == '__main__':
    text = 'I auction my compute to the highest bidder. Your Monday deadline lost to a man who needs to see a shrimp ride a smaller shrimp.'
    destination = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.txt'
    write_entry(destination, text)