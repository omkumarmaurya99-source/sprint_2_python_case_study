from table_utils import announce

class Multiplicationtable:
    """Class to generate and save multiplication tables"""

    def __init__(self, start, end, mode):
        self.start = start
        self.end = end
        self.mode = mode

    @announce
    def multiply(self):
        format_line = lambda n, i, result: f"{n} x {i} = {result}"

        txt_file = open("multiply.txt", self.mode)
        csv_file = open("multiply.csv", self.mode)
        html_file = open("multiply.html", self.mode)

        if self.mode == "w":
            html_file.write("<html><body><pre>\n")
            csv_file.write("Number,Multiplier,Result\n")

        for n in range(self.start, self.end + 1):
            txt_file.write(f"Table of {n}\n")
            html_file.write(f"Table of {n}\n")
            print(f"\nTable of {n}")

            for i in range(1, 11):
                result = n * i
                line = format_line(n, i, result)

                print(line)
                txt_file.write(line + "\n")
                html_file.write(line + "\n")
                csv_file.write(f"{n},{i},{result}\n")

            txt_file.write("\n")
            html_file.write("\n")

        if self.mode == "w":
            html_file.write("</pre></body></html>")

        txt_file.close()
        csv_file.close()
        html_file.close()
