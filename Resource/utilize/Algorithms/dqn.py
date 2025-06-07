# import torch
# import torch.nn as nn
# import torch.nn.functional as fn
# from tqdm import tqdm
# from matplotlib import pyplot as plt
# import pandas as pd
# import numpy as np
# import copy
# from utilize.Execution.execut import Execut as EX
# import random
# from collections import deque
# class DQNNetwork(nn.Module):
#     def __init__(self, input,h1,h2,output):
#         super().__init__()
#         self.layers=nn.Sequential(
#             nn.Linear(input,h1),
#             nn.ReLU(),
#             nn.Linear(h1,h2),
#             nn.ReLU(),
#             nn.Linear(h2,output),
            
#         )
    
#     def forward(self,x):
#         return self.layers(x)
 
 
# class ReplayBuffer:
#     def __init__(self, capacity):
#         self.buffer = deque(maxlen=capacity)

#     def push(self, state, action, reward, next_state, done):
#         self.buffer.append((state, action, reward, next_state, done))

#     def sample(self, batch_size):
#         batch = random.sample(self.buffer, batch_size)
#         states, actions, rewards, next_states, dones = zip(*batch)
#         return (
#             torch.stack(states),                                # ✅ درست شد
#             torch.tensor(actions, dtype=torch.int64).unsqueeze(1),
#             torch.tensor(rewards, dtype=torch.float32).unsqueeze(1),
#             torch.stack(next_states),                           # ✅ درست شد
#             torch.tensor(dones, dtype=torch.float32).unsqueeze(1)
#         )

#     def __len__(self):
#         return len(self.buffer)        

# class DQN:
#     def __init__(self,Resource_list,job_list,ue_zone):
#         self.Resource_list=copy.deepcopy(Resource_list)
#         self.Static_Resource_list=copy.deepcopy(Resource_list)
#         self.job_list=job_list
#         self.ue_zone=copy.deepcopy(ue_zone)
#         self.Static_ue_zone=copy.deepcopy(ue_zone)
#         self.convert_joblist_to_tasklist()
#         self.initialize_DQNNet()
#         self.run()
#         self.test()
#         self.plot()
        
#     def specific_task(self,id):
#         return self.task_list[id]   
    
    
    
     
#     def convert_joblist_to_tasklist(self):
#         task_list=[]
#         for device_id, task_id in self.job_list:
#            task_list.append(self.ue_zone[device_id+1]["workflow"][self.convert_task_id(task_id)])
#            self.task_list=task_list
           
           
           
           
#     def convert_task_id(self,task_id):
#         for i in range(len(task_id)):
#                 if task_id[i].isalpha() or task_id[i] == "0":
#                 # اگر آخرین کاراکتره و همچنان حرف یا صفره
#                     if i == len(task_id) - 1:
#                         task_id=0
#                 else:
#                     task_id =int(task_id[i:])
#                     break
#         return task_id 
    
    
    
    
    
    
#     def Preparing_data(self,task,resource):
#         make_span=self.ex.Time_exec(task["runtime"],resource["mips"])
#         queue_time=resource["time"]
#         return 1/(make_span+queue_time)
    
    
    
    
#     def Preparing_features(self,task):
#         current_feature=[]
#         ue_device=self.ue_zone[int(task["device_id"])+1]['specif']
#         self.Resource_list[len(self.Resource_list)-1]=ue_device
#         for resource in self.Resource_list:
#             current_feature.append(self.Preparing_data(task,resource))
#         return torch.Tensor(current_feature)
        
        
#     def apply_resource_to_task(self,resource,task,execution_time):
#         if resource=="Edge":
#             self.ue_zone[int(task["device_id"])+1]['specif']["time"]+=execution_time
#         else:
#             self.Resource_list[resource]["time"]+=execution_time

            
        
    
        
        
#     def initialize_DQNNet(self):
#         self.q_network=DQNNetwork(16,256,128,16)
#         self.target_network=DQNNetwork(16,256,128,16)
#         self.target_network.load_state_dict(self.q_network.state_dict())
#         self.target_network.eval()
#         self.optimizer =torch.optim.Adam(self.q_network.parameters(), lr=0.1)
#         self.replay_buffer = ReplayBuffer(10000)
#         self.batch_size = 120
#         self.gamma = 0.90
#         self.epsilon = 1
#         self.epsilon_min = 0.01
#         self.epsilon_decay = 0.995
#         self.update_target_every = 10
#         self.num_episodes = 300
#         self.action_space=np.arange(16)
#         self.current_state_index=0
#         self.losses=[]
#         self.ex=EX()
#         self.cretion=nn.MSELoss()
        
#     def choice_action(self):
 
#         if random.random() < self.epsilon:
#             self.action=np.random.choice(self.action_space) 
#             # print(f"chose random action :{self.action} ")
#         else:
#            with torch.no_grad():
#                current_feature=self.Preparing_features(self.task_list[self.current_state_index][0])
#                self.action=self.q_network(current_feature).argmax().item()
#             #    print(f"chose network action :{self.action} ")
        
#         # print(self.action)
               
#     def env_step(self):
#         self.current_state=self.Preparing_features(self.task_list[self.current_state_index][0])
#         # print(f"task index : {self.current_state_index} \n\n current state :{self.current_state} ")
#         self.reward=-(self.ex.Time_exec(self.task_list[self.current_state_index][0]["runtime"],self.Resource_list[self.action]["mips"])+self.Resource_list[self.action]["time"])
#         # print(f"reward is : {self.reward} ")
#         # print(f"resource before apply action is:{self.Resource_list} ")
#         self.apply_resource_to_task(self.action,self.task_list[self.current_state_index][0],-(self.reward))
#         # print(f"\n\n\n\nresource after apply action is:{self.Resource_list} ")
#         self.current_state_index+=1
#         self.next_state=self.Preparing_features(self.task_list[self.current_state_index][0])
#         self.done=True if self.current_state_index==len(self.task_list)-1 else False
#         # print(f"task next index : {self.current_state_index} \n\n next state :{self.next_state} ")
#     def reset_state(self):
#         self.ue_zone=copy.deepcopy(self.Static_ue_zone)
#         self.Resource_list=copy.deepcopy(self.Static_Resource_list) 
#     def run(self):
#         for episode in tqdm(range(self.num_episodes)):
#             # print(f"itteration {episode} of {self.num_episodes}")
#             self.reset_state()
#             self.current_state_index =0
#             total_reward = 0
#             total_losees=0
#             for t in range(500):
#                 # print(f"itteration {t} of 500 of main iter {episode}")
#                 # انتخاب عمل با سیاست ε-greedy
#                 self.choice_action()
#                 self.env_step()
#                 self.replay_buffer.push(self.current_state, self.action, self.reward, self.next_state,self.done)
#                 # print(f"\n\n self.current_state {self.current_state}\
#                 #      \n\n self.action {self.action}\
#                 #      \n\n self.reward {self.reward}\
#                 #      \n\n self.next_state {self.next_state}\
#                 #     \n\n self.done {self.done}")
#                 total_reward += self.reward
               
#                 # آموزش اگر داده کافی داریم
#                 if len(self.replay_buffer) >= self.batch_size:
#                     states, actions, rewards, next_states, dones = self.replay_buffer.sample(self.batch_size)
#                     # print(f"\n states= {states},\n actions= {actions},\n rewards= {rewards},\n next_states= {next_states},\n dones= {dones}")
#                     # محاسبه مقدار هدف
#                     with torch.no_grad():
#                         next_q_values = self.target_network(next_states).max(1, keepdim=True)[0]
#                         # print(f"\n ***************************************\n rewards is:\n {rewards} \n\n next_q_values is:\n {len(next_q_values)} \
#                         #     \n\n\n done is \n {dones}")
                    
#                         target = rewards + self.gamma * next_q_values * (1 - dones)
#                     current_q_values = self.q_network(states).gather(1, actions)
        
#                     # print(f"\n ***************************************\n next_q_values is:\n {next_q_values} \n\n curent_q_values is:\n {current_q_values}")
               
#                     loss =self.cretion(current_q_values, target)
#                     # print(f"episode {episode}  and iter {t}  and  loss is {loss}")
#                     self.optimizer.zero_grad()
#                     loss.backward()
#                     self.optimizer.step()
#                     total_losees+=loss.item()
#                 if self.done:
#                     break
#             self.losses.append(total_losees)
#             # آپدیت شبکه هدف
#             if episode % self.update_target_every == 0:
#                 self.target_network.load_state_dict(self.q_network.state_dict())
#             # کاهش ε برای اکتشاف کمتر
#             self.epsilon = max(self.epsilon * self.epsilon_decay, self.epsilon_min)
#             # print(f"Episode {episode} - Total Reward: {total_reward}, Epsilon: {self.epsilon:.3f}")
    
    
    
#     def test(self):
#         output=[]
#         self.reset_state()
#         for i in range(len(self.task_list)):
#             with torch.no_grad():
#                current_feature=self.Preparing_features(self.task_list[i][0])
#                output.append(self.q_network(current_feature).argmax().item())
#         print(output)
    
#     def plot(self):
#         plt.plot(range(len(self.losses)),self.losses)
#         plt.show()



import torch
import torch.nn as nn
import torch.optim as optim
import torch.nn.functional as F
import numpy as np
import random
from collections import deque, namedtuple
import matplotlib.pyplot as plt
import os
from tqdm import tqdm
# Hyperparameters
BUFFER_SIZE = int(1e5)  # Replay buffer size
BATCH_SIZE = 64         # Minibatch size
GAMMA = 0.99            # Discount factor
TAU = 1e-3              # For soft update of target parameters
LR = 5e-4               # Learning rate
UPDATE_EVERY = 4        # How often to update the network
TARGET_UPDATE_EVERY = 100 # How often to update the target network ( Dueling DQN concept often updates target less frequently)

# Define device
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# --- Environment Definition (MODIFIED Reward, NO Workload Reduction during episode) ---
class TaskAllocationEnv:
    def __init__(self, num_resources=5, max_task_duration=20, min_task_duration=1):
        self.num_resources = num_resources
        self.max_task_duration = max_task_duration
        self.min_task_duration = min_task_duration
        
        self.resource_workload = np.zeros(self.num_resources, dtype=np.float32)
        self.current_task_duration = np.float32(0) # Will be set in reset
        self.tasks_processed_in_episode = 0

    def _generate_new_task(self):
        return np.float32(random.randint(self.min_task_duration, self.max_task_duration))

    def reset(self):
        self.resource_workload = np.zeros(self.num_resources, dtype=np.float32)
        self.current_task_duration = self._generate_new_task()
        self.tasks_processed_in_episode = 0
        # State: [workload_res1, ..., workload_resN, current_task_duration]
        state = np.concatenate((self.resource_workload, [self.current_task_duration])).astype(np.float32)
        return state

    def step(self, action_selected): # action_selected is the index of the chosen resource
        if not (0 <= action_selected < self.num_resources):
            raise ValueError(f"Invalid action: {action_selected}. Must be between 0 and {self.num_resources-1}")

        # --- New Reward Calculation (User Idea + Correction) ---
        possible_original_rewards = []
        task_exec_time = self.current_task_duration

        for i in range(self.num_resources):
            workload_on_resource_i = self.resource_workload[i]
            original_reward_i = -1.0 * (task_exec_time + workload_on_resource_i)
            possible_original_rewards.append(original_reward_i)

        r_best_original = np.max(possible_original_rewards) # Least negative
        r_selected_original = possible_original_rewards[action_selected]

        if r_selected_original == 0: # Should not happen if task_exec_time > 0
            if r_best_original == 0:
                normalized_reward = 1.0
            else: # selected is 0, best is negative (better) -> this case is problematic, means selected is "infinitely" worse or best is impossible
                normalized_reward = 0.0 # Or a very small number, effectively a large penalty
        elif r_selected_original > 0 : # Should not happen with negative rewards
             normalized_reward = 0.0 # Error case
        else: # Both r_best_original and r_selected_original are <= 0 and r_selected_original is not 0
            normalized_reward = r_best_original / r_selected_original
        # This normalized_reward will be in (0, 1], where 1 is optimal for the current step.
        # --- End New Reward Calculation ---

        # Update the workload of the chosen resource (Accumulates for batch t=0 scenario)
        self.resource_workload[action_selected] += task_exec_time

        # Generate the next task for the next state
        self.current_task_duration = self._generate_new_task()
        self.tasks_processed_in_episode += 1

        next_state = np.concatenate((self.resource_workload, [self.current_task_duration])).astype(np.float32)
        
        # Episode ends after a fixed number of tasks (e.g., batch size)
        done = self.tasks_processed_in_episode >= 100 

        return next_state, float(normalized_reward), done, {}

    def get_state_size(self):
        return self.num_resources + 1 # workloads + current_task_duration

    def get_action_size(self):
        return self.num_resources

# --- Q-Network Definition (Unchanged) ---
class QNetwork(nn.Module):
    def __init__(self, state_size, action_size, seed, fc1_units=64, fc2_units=64):
        super(QNetwork, self).__init__()
        self.seed = torch.manual_seed(seed)
        self.fc1 = nn.Linear(state_size, fc1_units)
        self.fc2 = nn.Linear(fc1_units, fc2_units)
        self.fc3 = nn.Linear(fc2_units, action_size)

    def forward(self, state):
        x = F.relu(self.fc1(state))
        x = F.relu(self.fc2(x))
        return self.fc3(x)

# --- Replay Buffer (Unchanged) ---
Experience = namedtuple("Experience", field_names=["state", "action", "reward", "next_state", "done"])

class ReplayBuffer:
    def __init__(self, action_size, buffer_size, batch_size, seed):
        self.action_size = action_size # Not directly used in this implementation of ReplayBuffer
        self.memory = deque(maxlen=buffer_size)
        self.batch_size = batch_size
        self.seed = random.seed(seed)
        np.random.seed(seed) # Seed numpy for sampling if used, though random.sample is Python's random

    def add(self, state, action, reward, next_state, done):
        e = Experience(state, action, reward, next_state, done)
        self.memory.append(e)

    def sample(self):
        experiences = random.sample(self.memory, k=self.batch_size)
        states = torch.from_numpy(np.vstack([e.state for e in experiences if e is not None])).float().to(device)
        actions = torch.from_numpy(np.vstack([e.action for e in experiences if e is not None])).long().to(device)
        rewards = torch.from_numpy(np.vstack([e.reward for e in experiences if e is not None])).float().to(device)
        next_states = torch.from_numpy(np.vstack([e.next_state for e in experiences if e is not None])).float().to(device)
        dones = torch.from_numpy(np.vstack([e.done for e in experiences if e is not None]).astype(np.uint8)).float().to(device)
        return (states, actions, rewards, next_states, dones)

    def __len__(self):
        return len(self.memory)

# --- DQN Agent (MODIFIED to return loss from learn, include save/load) ---
class DQNAgent:
    def __init__(self, state_size, action_size, seed):
        self.state_size = state_size
        self.action_size = action_size
        self.seed = random.seed(seed) # Python's random for epsilon greedy
        np.random.seed(seed) # Numpy's random for agent's internal choices if any

        # Q-Network
        self.qnetwork_local = QNetwork(state_size, action_size, seed).to(device)
        self.qnetwork_target = QNetwork(state_size, action_size, seed).to(device)
        self.optimizer = optim.Adam(self.qnetwork_local.parameters(), lr=LR)

        # Replay memory
        self.memory = ReplayBuffer(action_size, BUFFER_SIZE, BATCH_SIZE, seed)
        self.t_step = 0 # For UPDATE_EVERY
        self.target_update_counter = 0 # For TARGET_UPDATE_EVERY

    def step(self, state, action, reward, next_state, done):
        self.memory.add(state, action, reward, next_state, done)
        current_loss = None 

        self.t_step = (self.t_step + 1) % UPDATE_EVERY
        if self.t_step == 0:
            if len(self.memory) > BATCH_SIZE:
                experiences = self.memory.sample()
                current_loss = self.learn(experiences, GAMMA)
        
        self.target_update_counter = (self.target_update_counter + 1) % TARGET_UPDATE_EVERY
        if self.target_update_counter == 0:
             self.soft_update(self.qnetwork_local, self.qnetwork_target, TAU)
        
        return current_loss


    def act(self, state, eps=0.):
        state_t = torch.from_numpy(state).float().unsqueeze(0).to(device)
        self.qnetwork_local.eval()
        with torch.no_grad():
            action_values = self.qnetwork_local(state_t)
        self.qnetwork_local.train()

        if random.random() > eps:
            return np.argmax(action_values.cpu().data.numpy())
        else:
            return random.choice(np.arange(self.action_size))

    def learn(self, experiences, gamma):
        states, actions, rewards, next_states, dones = experiences

        Q_targets_next = self.qnetwork_target(next_states).detach().max(1)[0].unsqueeze(1)
        Q_targets = rewards + (gamma * Q_targets_next * (1 - dones))
        Q_expected = self.qnetwork_local(states).gather(1, actions)

        loss = F.mse_loss(Q_expected, Q_targets)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
        
        return loss.item() # Return loss value

    def soft_update(self, local_model, target_model, tau):
        for target_param, local_param in zip(target_model.parameters(), local_model.parameters()):
            target_param.data.copy_(tau*local_param.data + (1.0-tau)*target_param.data)

    def save_model(self, filepath="dqn_model.pth"):
        torch.save(self.qnetwork_local.state_dict(), filepath)
        print(f"\nModel saved to {filepath}")

    def load_model(self, filepath="dqn_model.pth"):
        if os.path.exists(filepath):
            state_dict = torch.load(filepath, map_location=device) # Ensure correct device mapping
            self.qnetwork_local.load_state_dict(state_dict)
            self.qnetwork_target.load_state_dict(state_dict) # Keep target consistent
            self.qnetwork_local.eval() 
            self.qnetwork_target.eval()
            print(f"Model loaded from {filepath} and set to evaluation mode.")
        else:
            print(f"Error: No model found at {filepath}. Starting from scratch or halting.")
            # raise FileNotFoundError(f"Model file not found: {filepath}") # Optionally raise error

# --- Training Loop (MODIFIED to track and return losses) ---
def train_dqn(env, agent, n_episodes=2000, max_t_per_episode=100, eps_start=1.0, eps_end=0.01, eps_decay=0.995, model_save_path="dqn_task_alloc_model.pth"):
    all_scores = []
    scores_window = deque(maxlen=100)
    all_episode_avg_losses = [] # Store average loss for each episode
    eps = eps_start

    print(f"Starting training for {n_episodes} episodes...")
    for i_episode in tqdm(range(1, n_episodes + 1)):
        state = env.reset()
        episode_score = 0
        current_episode_losses = []

        for t in range(max_t_per_episode): # max_t is the number of tasks in the batch
            action = agent.act(state, eps)
            next_state, reward, done, _ = env.step(action)
            
            loss_value = agent.step(state, action, reward, next_state, done) 
            
            state = next_state
            episode_score += reward # Sum of normalized rewards
            if loss_value is not None:
                current_episode_losses.append(loss_value)
            if done:
                break
        
        scores_window.append(episode_score)
        all_scores.append(episode_score)
        eps = max(eps_end, eps_decay * eps)
        
        avg_loss_str = "N/A"
        if current_episode_losses:
            avg_loss_this_episode = np.mean(current_episode_losses)
            all_episode_avg_losses.append(avg_loss_this_episode)
            avg_loss_str = f"{avg_loss_this_episode:.4f}"
        else: # If no learning steps in this episode (e.g. too short, or buffer not full)
            all_episode_avg_losses.append(None) # Placeholder for plotting

        print(f'\rEpisode {i_episode}\tAvg Score (Window): {np.mean(scores_window):.2f}\tAvg Loss: {avg_loss_str}\tEpsilon: {eps:.3f}', end="")
        if i_episode % 100 == 0:
            print(f'\rEpisode {i_episode}\tAvg Score (Window): {np.mean(scores_window):.2f}\tAvg Loss: {avg_loss_str}\tEpsilon: {eps:.3f}')
            
    agent.save_model(model_save_path)
    return all_scores, all_episode_avg_losses

# --- Main Execution Block ---
if __name__ == '__main__':
    # Configuration
    ENV_SEED = 42
    AGENT_SEED = 42 # Can be different from env_seed, affects network init and agent's RNG
    NUM_EPISODES_TRAIN = 1000 # Adjust as needed
    MAX_TASKS_PER_EPISODE = 100 # Should match env's 'done' condition if it's fixed
    MODEL_SAVE_FILENAME = "final_dqn_model.pth"

    # Seeds for reproducibility
    random.seed(ENV_SEED)
    np.random.seed(ENV_SEED) # For environment's task generation if it uses numpy.random
    # Agent seed is passed to DQNAgent constructor for its internal seeding

    print(f"Using device: {device}")

    # Initialize Environment and Agent
    env = TaskAllocationEnv(num_resources=5, max_task_duration=20, min_task_duration=5)
    state_size = env.get_state_size()
    action_size = env.get_action_size()
    
    print(f"State size: {state_size}, Action size: {action_size}")
    agent = DQNAgent(state_size=state_size, action_size=action_size, seed=AGENT_SEED)

    # --- Train the Agent ---
    scores, losses = train_dqn(
        env, 
        agent, 
        n_episodes=NUM_EPISODES_TRAIN, 
        max_t_per_episode=MAX_TASKS_PER_EPISODE,
        model_save_path=MODEL_SAVE_FILENAME
    )
    print("\n--- Training Finished ---")

    # --- Plotting Scores and Losses on Separate Subplots ---
    # Filter out None values from losses for plotting, if any
    plot_losses = [l for l in losses if l is not None]
    loss_indices = [i for i, l in enumerate(losses) if l is not None]

    fig, axs = plt.subplots(2, 1, figsize=(10, 8), sharex=True) # 2 rows, 1 column

    # Plot Scores
    axs[0].plot(np.arange(1, len(scores) + 1), scores, label='Score per Episode')
    # Moving average for scores
    scores_rolling_avg = np.convolve(scores, np.ones(100)/100, mode='valid')
    axs[0].plot(np.arange(100, len(scores_rolling_avg) + 100), scores_rolling_avg, label='Avg Score (Window 100)', color='red')
    axs[0].set_ylabel('Total Reward (Normalized)')
    axs[0].set_title('DQN Training Performance: Scores')
    axs[0].legend(loc='upper left')
    axs[0].grid(True)

    # Plot Losses
    if plot_losses:
        axs[1].plot(np.array(loss_indices) + 1, plot_losses, label='Avg Loss per Episode', color='green')
        # Moving average for losses
        if len(plot_losses) >= 100:
            losses_rolling_avg = np.convolve(plot_losses, np.ones(100)/100, mode='valid')
            axs[1].plot(np.array(loss_indices[:len(losses_rolling_avg)]) + 100 -1, losses_rolling_avg, label='Avg Loss (Window 100)', color='orange')

        axs[1].set_ylabel('Average Loss')
        axs[1].set_xlabel('Episode #')
        axs[1].set_title('DQN Training Performance: Loss')
        axs[1].legend(loc='upper left')
        axs[1].grid(True)
    else:
        axs[1].set_title('No loss data to plot.')
        axs[1].set_xlabel('Episode #')


    plt.tight_layout()
    plt.show()

    # --- Example of Loading and Testing the Trained Agent ---
    print("\n--- Testing Trained Agent (Loading from file) ---")
    
    # Create a new agent instance (or reuse, but for testing load, new is better)
    # Use a different seed for test agent instantiation if desired, or same for consistency
    test_agent_seed = AGENT_SEED + 1 
    test_agent = DQNAgent(state_size=state_size, action_size=action_size, seed=test_agent_seed)
    
    try:
        test_agent.load_model(MODEL_SAVE_FILENAME)
        
        test_env = TaskAllocationEnv(num_resources=5, max_task_duration=20, min_task_duration=5) # Fresh env for testing
        state = test_env.reset()
        total_test_reward = 0
        num_test_tasks = 20 # Number of tasks for this quick test run

        print(f"\nRunning loaded model for {num_test_tasks} tasks:")
        for i_task in range(num_test_tasks):
            action = test_agent.act(state, eps=0.0) # Greedy policy for testing
            next_state, reward, done, _ = test_env.step(action)
            print(f"  Task {i_task+1}: State ( workloads: {state[:test_env.num_resources].astype(int)}, task: {state[test_env.num_resources]:.0f} ) -> Action: {action}, Reward: {reward:.3f}")
            state = next_state
            total_test_reward += reward
            if done: # Should match environment's episode length
                print("  Episode ended during test run. Resetting env for further test steps if any.")
                state = test_env.reset() # Reset if an episode ends to continue test

        print(f"Total normalized reward over {num_test_tasks} test tasks: {total_test_reward:.3f}")
        print(f"Final resource workloads in test: {test_env.resource_workload.astype(int)}")

    except FileNotFoundError:
        print(f"Could not run test: Model file '{MODEL_SAVE_FILENAME}' not found.")
    except Exception as e:
        print(f"An error occurred during testing: {e}")