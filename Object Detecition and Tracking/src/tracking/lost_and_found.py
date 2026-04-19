class LostAndFound:
    def __init__(self):
        self.detected_persons = set()
        self.target_id = None # ID of the person we are manually looking for

    def register_appearance(self, track_id):
        self.detected_persons.add(track_id)

    def set_target_person(self, track_id):
        self.target_id = track_id

    def is_target(self, track_id):
        return self.target_id == track_id

    def get_summary(self):
        return {
            "total_unique_people": len(self.detected_persons),
            "target_found": self.target_id in self.detected_persons if self.target_id else False
        }

lost_and_found_system = LostAndFound()
