def log_new_tickets(tickets, new_tickets):
    for ticket in new_tickets:
        tickets.append(ticket)
def resolve_tickets(tickets, num_to_resolve):
    resolve = []
    for i in range(num_to_resolve):
        if len(tickets) > 0:
            resolve.append(tickets.pop(0))
        else:
            break
    return resolve 
def close_ticket(tickets, ticket_id):
    if ticket_id in tickets:
        tickets.remove(ticket_id)
        return True 
    else:
        return False
def manage_tickets(initial_tickets, new_tickets_to_log, tickets_to_resolve, ticket_to_close):
    tickets = initial_tickets.copy()
    log_new_tickets(tickets, new_tickets_to_log)
    close_ticket(tickets, ticket_to_close)
    resolve = resolve_tickets(tickets, tickets_to_resolve)
    return tickets, resolve 

# Testing Inputs:
initial = [4501, 4502, 4503, 4504]
new = [4505, 4506]
resolve_count = 2
close_id = 4502

final_state, resolved = manage_tickets(initial, new, resolve_count, close_id)
print('\n\nTest Case 1 Results:')
print(f'final_state: {final_state}')
print(f'resolved:  {resolved}')
print(f'\nOriginal list (should be unchanged):  {initial}\n')
