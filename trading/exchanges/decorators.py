import time
from typing import Any

import iqoptionapi.stable_api as iqoptionapi
import iqoptionapi.constants as OP_code

WAIT_INTERVAL = 0.01

class IQOptionAPIDecorator(iqoptionapi.IQ_Option):    
    def check_win_v4(self, id_number):
        while True:
            try:
                if self.api.socket_option_closed[id_number] != None:
                    break
            except:
                pass
            time.sleep(0.5)
        x = self.api.socket_option_closed[id_number]
        return x['msg']['win'], (0 if x['msg']['win'] == 'equal' else float(x['msg']['sum']) * -1 if x['msg']['win'] == 'loose' else float(x['msg']['win_amount']) - float(x['msg']['sum']))


    def get_candles(self, ACTIVES: str, interval: int, count: int, endtime: float):
        self.api.candles.candles_data = []
        if(ACTIVES not in OP_code.ACTIVES):
            raise Exception(f'Asset {ACTIVES} not found on constants')
        
        while True:   
            self.api.getcandles(OP_code.ACTIVES[ACTIVES], interval, count, endtime)
            while(self.check_connect() and not self.api.candles.candles_data):
                time.sleep(0.05)
            if(self.api.candles.candles_data):
                break
        return self.api.candles.candles_data
    
    
    def get_all_init_v2(self) -> dict[str, Any]:
        self.api.api_option_init_all_result_v2.clear()

        if(self.check_connect() == False):
            self.connect()

        self.api.get_api_option_init_all_v2()
        start_time = time.time()
        while(not self.api.api_option_init_all_result_v2):
            if(time.time() - start_time >= 30):
                break
            time.sleep(WAIT_INTERVAL)
        return self.api.api_option_init_all_result_v2 # type: ignore

    def get_balances(self):
        self.api.balances_raw = None
        self.api.get_balances()
        while(self.api.balances_raw is None):
            time.sleep(WAIT_INTERVAL)
        return self.api.balances_raw

    def get_profile_ansyc(self):
        while(self.api.profile.msg is None):
            time.sleep(WAIT_INTERVAL)
        return self.api.profile.msg
