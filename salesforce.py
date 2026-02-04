from simple_salesforce import Salesforce

class SalesforceClient:
    def __init__(self, consumer_key, consumer_secret, domain='login'):
        self.sf = Salesforce(
            consumer_key=consumer_key,
            consumer_secret=consumer_secret,
            domain=domain
        )

    def query(self, soql):
        return self.sf.query(soql)

    def create_record(self, object_name, data):
        return self.sf.__getattr__(object_name).create(data)

    def update_record(self, object_name, record_id, data):
        return self.sf.__getattr__(object_name).update(record_id, data)

    def delete_record(self, object_name, record_id):
        return self.sf.__getattr__(object_name).delete(record_id)