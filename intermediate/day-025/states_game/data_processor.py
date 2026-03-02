import pandas
import random

DATA_PATH = 'intermediate\\day-025\\states_game\\50_states.csv'
RESULT_PATH = 'intermediate\\day-025\\states_game\\result.csv'

class Proccessor:
    def __init__(self):
        self.locations = self.load_csv()
        
    def get_random_state(self):
        state = random.choice(self.locations['state'])
        column = self.locations[self.locations.state == str(state)]
        
         # Remove the selected row from self.locations
        self.locations = self.locations[self.locations.state != str(state)].reset_index(drop=True)
        
        return state ,column.x.item(), column.y.item()
    
    def load_csv(self):
        return pandas.read_csv(DATA_PATH)
    
    def generate_result_csv(self):
        self.locations.to_csv(RESULT_PATH)
