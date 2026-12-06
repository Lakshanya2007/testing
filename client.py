
import socket
import json

HOST = "127.0.0.1"
PORT = 5000

test_cases = [
    {
        "name": "Test Case 1 - Normal Transactions",
        "data": {
            "opening_balance": 2000,
            "transactions": [
                {"id": "T101", "type": "deposit", "amount": 5000},
                {"id": "T102", "type": "withdrawal", "amount": 1200},
                {"id": "T103", "type": "deposit", "amount": 3000},
                {"id": "T104", "type": "withdrawal", "amount": 800},
                {"id": "T105", "type": "withdrawal", "amount": 2500}
            ]
        }
    },
    {
        "name": "Test Case 2 - Invalid Transaction",
        "data": {
            "opening_balance": 2000,
            "transactions": [
                {"id": "T201", "type": "deposit", "amount": -500}
            ]
        }
    },
    {
        "name": "Test Case 3 - High-Value Transaction",
        "data": {
            "opening_balance": 1000,
            "transactions": [
                {"id": "T301", "type": "deposit", "amount": 2500},
                {"id": "T302", "type": "withdrawal", "amount": 300}
            ]
        }
    }
]


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        print("Connected to Bank Transaction Analyzer Server")

        reader = client.makefile("r", encoding="utf-8")

        with reader:
            for test in test_cases:
                print("\n" + "=" * 45)
                print(test["name"])
                print("=" * 45)

                message = json.dumps(test["data"]) + "\n"
                client.sendall(message.encode("utf-8"))

                response = reader.readline()

                if not response:
                    print("Server disconnected.")
                    break

                result = json.loads(response)

                print("Status:", result["status"])
                print("Final FSM State:", result["final_state"])

                if result["status"] == "SUCCESS":
                    print("Number of Transactions:", result["transaction_count"])
                    print("Total Deposits: Rs.", result["total_deposits"])
                    print("Total Withdrawals: Rs.", result["total_withdrawals"])
                    print("Final Balance: Rs.", result["final_balance"])
                    print("Balance Formula:", result["balance_formula"])
                    print("High-Value Transactions:")

                    if result["high_value_transactions"]:
                        for transaction in result["high_value_transactions"]:
                            print(transaction)
                    else:
                        print("None")
                else:
                    print("Reason:", result["message"])


if __name__ == "__main__":
    start_client()
