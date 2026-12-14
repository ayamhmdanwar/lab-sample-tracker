class Sample:
    def __init__(self, sample_id, patient_name, sample_type):
        self.sample_id = sample_id
        self.patient_name = patient_name
        self.sample_type = sample_type
        self.status = "Received"

    def __str__(self):
        return f"{self.sample_id} - {self.patient_name} ({self.sample_type}) - {self.status}"

class Lab:
    def __init__(self):
        self.samples = []

    def add_sample(self, sample):
        self.samples.append(sample)

    def get_sample(self, sample_id):
        for s in self.samples:
            if s.sample_id == sample_id:
                return s
        return "Not Found"

    def list_samples(self):
        for s in self.samples:
            print(s)

lab = Lab()
lab.add_sample(Sample("S001", "Ahmed", "Blood"))
lab.add_sample(Sample("S002", "Mona", "DNA"))
lab.list_samples()
print(lab.get_sample("S001"))
