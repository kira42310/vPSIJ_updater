from os import getenv
from sys import argv
import grpc
from . import updater_pb2
from . import updater_pb2_grpc

def update():
  mode = argv[ 1 ]
  if mode == "1":
    grpc_server = argv[ 2 ]
    secure = bool( int( argv[ 3 ] ) )
    response = argv[ 4 ]

    if secure:
      sechannel = grpc.secure_channel
    else:
      sechannel = grpc.insecure_channel

    with sechannel( grpc_server ) as channel:
      stub = updater_pb2_grpc.UpdateServiceStub( channel )
      request = updater_pb2.UpdateRequest( state = response )
      print( f'{request.state}' )
      response = stub.UpdateStatus( request )
      print( f'{response.result}' )

  else:
    status_file_loc = argv[ 2 ]
    status = argv[ 3 ]
    with open( status_file_loc, 'w' ) as status_file:
      status_file.write( status )
