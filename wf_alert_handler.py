
def split_alerts(alerts):
    alerts_list = alerts.split('},{')
    return alerts_list

def get_alert_reward(alert):
    reward_amount = alert.count('"type":')
    if reward_amount == 0:
        raise KeyError("Alert has no reward")
    rewards = []
    reward_end_index = 0

    for i in range(reward_amount):
        reward_start_index = alert.find('"type":', reward_end_index)

        j = reward_start_index

        while j < len(alert):
            if alert[j] == ',':
                reward_end_index = j
                break
            j += 1

        rewards.append(alert[reward_start_index:reward_end_index])
        print(alert[reward_start_index:reward_end_index])

    return rewards




