def find_log_entries(log_type):
    with open("../data_test/application.log", "r") as application_log:
        for line in application_log:
            if log_type in line:
                print(line)


find_log_entries("ERROR")


def service_tickets(total):
    for x in range(1, total + 1):
        yield f"Талон №{x}"


tickets = service_tickets(3)
print(next(tickets))

for ticket in tickets:
    print(ticket)
