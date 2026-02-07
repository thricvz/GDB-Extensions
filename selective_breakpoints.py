import gdb

# not the most rigourous but it is what it is
def extract_breakpoint_id(result) : 
    result = result.split(" ")
    index = result.index("Breakpoint") + 1
    return result[index]

class selective_breakpoint_manager:
    def __init__(self):
        self.breakpoints = []
        self.breakpoint_id = {}
        self.breakpoints_enabled = False

    def add_breakpoint(self, breakpoint): 
        try:
            if breakpoint in self.breakpoints:
                raise Exception("This selective breakpoint already exists")

            id = extract_breakpoint_id(gdb.execute(f"break {breakpoint}", to_string=True))

            print("Created new selective breakpoint")

            self.breakpoints.append(breakpoint)
            self.breakpoint_id[breakpoint] = id
            self.breakpoints_enabled = True

        except Exception as error: 
            print(error)


    def disable_breakpoints(self):
        try:
            if not self.breakpoints_enabled :
                raise Exception("Breakpoints already disabled")

            print("Selective breakpoints have been disabled")

            for breakpoint in self.breakpoints:
                breakpoint_identifier = self.breakpoint_id[breakpoint]
                gdb.execute(f"d {breakpoint_identifier}")

            self.breakpoint_id = {}
            self.breakpoints_enabled = False

        except Exception as error: 
            print(error)

    def enable_breakpoints(self):
        try:
            if self.breakpoints_enabled :
                raise Exception("Breakpoints already enabled")

            for breakpoint in self.breakpoints:
                self.breakpoint_id[breakpoint] = extract_breakpoint_id(
                    gdb.execute(f"break {breakpoint}", to_string=True)
                )

            self.breakpoints_enabled = True            

        except Exception as error : 
            print(error)

    def delete_all_breakpoints(self): 
        if self.breakpoints_enabled:
            self.disable_breakpoints()
        self.breakpoints = []

class enable_selective_breakpoints(gdb.Command):
    def __init__(self, break_point_manager):
        super (enable_selective_breakpoints, self).__init__ ("be", gdb.COMMAND_USER)
        self.manager = break_point_manager
        
    def invoke(self, argument, from_tty): 
        print("launched enable")
        self.manager.enable_breakpoints()

class disable_selective_breakpoints(gdb.Command):
    def __init__(self, break_point_manager):
        super (disable_selective_breakpoints, self).__init__ ("bd", gdb.COMMAND_USER)
        self.manager = break_point_manager
        
    def invoke(self, argument, from_tty): 
        self.manager.disable_breakpoints()

class delete_selective_breakpoints(gdb.Command):
    def __init__(self, break_point_manager):
        super (delete_selective_breakpoints, self).__init__ ("br", gdb.COMMAND_USER)
        self.manager = break_point_manager
        
    def invoke(self, argument, from_tty): 
        print("launched delete")
        self.manager.delete_all_breakpoints()

class create_selective_breakpoint(gdb.Command):
    def __init__(self, break_point_manager):
        super (create_selective_breakpoint, self).__init__ ("bb", gdb.COMMAND_USER)
        self.manager = break_point_manager
        
    def invoke(self, breakpoint_name, from_tty): 
        if breakpoint_name != "":
            self.manager.add_breakpoint(breakpoint_name)


BREAKPOINT_MANAGER = selective_breakpoint_manager()
# command is "be" for enable breakpoints
enable_selective_breakpoints(BREAKPOINT_MANAGER)

# command is "bd" for disabling breakpoints
disable_selective_breakpoints(BREAKPOINT_MANAGER)

# command is "bd" for disabling breakpoints
delete_selective_breakpoints(BREAKPOINT_MANAGER)

# command is "bb" creating selective_breakpoint
create_selective_breakpoint(BREAKPOINT_MANAGER)
