from locust import HttpUser, task

class TradingUser(HttpUser):

    @task
    def trade(self):
        self.client.get("/")
