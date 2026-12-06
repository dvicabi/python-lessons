import io

def sum_stream(stream):
    total = 0
    for line in stream:
        cleaned = line.strip()
        if cleaned != "":
            total = total + int(cleaned)
    return total

stream = io.StringIO('2\n\n 6 \n9\n')
result = sum_stream(stream)
print(result)
