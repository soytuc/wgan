# import torch
import argparse
import time
# import numpy as np
# import time
# from ganwithsubmodels.WCSpacesNewDatasetNonGPUNormalizedClusters \
#     import WCSpacesDatasetGPU
# import pytorch_lightning as pl
# import csv
# from pytorch_lightning import LightningDataModule, LightningModule, Trainer
# from functools import reduce
from PIL import Image
import matplotlib.pyplot as plt
#
# import torch.nn.functional as F
import rospy
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import zmq
import numpy as np
parser = argparse.ArgumentParser()
parser.add_argument('--start_state', default='0_0_0_0_0_0_0')
parser.add_argument('--goal_state', default='0_0_0_0_0_0_0')
parser.add_argument('--number_of_experiment',default='0')
opt=parser.parse_args()

context = zmq.Context()
socket = context.socket(zmq.REQ)

socket.connect("tcp://localhost:5555")
# Linux may require using the host IP or --add-host=host.docker.internal:host-gateway
rospy.init_node("capture_once")

bridge = CvBridge()

# Wait for one RGB image
rgb_msg = rospy.wait_for_message("/camera/color/image_raw", Image)

depth_msg = rospy.wait_for_message("/camera/depth/image_raw", Image)

rgb = bridge.imgmsg_to_cv2(rgb_msg, desired_encoding="passthrough")
# rgb=np.transpose(rgb,[2,0,1])/255
# depth=depth/10000
print(rgb.shape, rgb.dtype)
# print(depth_msg.shape)
# Wait for one depth image
depth = bridge.imgmsg_to_cv2(depth_msg, desired_encoding="passthrough")
# plt.imshow(depth)
# plt.show()
print("Converting start state")
start_state=np.fromstring(opt.start_state[:-1],dtype=float,sep='_')
print("Converting end state")
goal_state=np.fromstring(opt.goal_state[:-1],dtype=float,sep='_')

x = [start_state[0:7],goal_state[0:7],rgb,depth]
start_epoch = time.time()
socket.send_pyobj(x)

y = socket.recv_pyobj()
print(y)

print(rgb.shape, rgb.dtype)
print(depth.shape, depth.dtype)
print()
if(len(y)>0):
    np.savetxt('/my_ram_disk/waypoints.csv',y,delimiter=',')
    end_epoch = time.time()
    print(end_epoch-start_epoch )

exit(0)

exit(0)
resolution=32
# print('Before start passing arguments')
parser = argparse.ArgumentParser()
parser.add_argument('start_state', default='1_1_1_0_0_0_0')
parser.add_argument('goal_state', default='1_0_0_0_0_0_0')
parser.add_argument('number_of_experiment',default='0')
opt=parser.parse_args()

rospy.init_node("capture_once")

bridge = CvBridge()

# Wait for one RGB image
rgb_msg = rospy.wait_for_message("/camera/color/image_raw", Image)

print(rgb_msg.encoding)
depth_msg = rospy.wait_for_message("/camera/depth/image_rect_raw", Image)
print(depth_msg.encoding)

rgb = bridge.imgmsg_to_cv2(rgb_msg, desired_encoding="bgr8")
# Wait for one depth image
depth = bridge.imgmsg_to_cv2(depth_msg, desired_encoding="passthrough")
rgb=np.transpose(rgb,[2,0,1])/255
depth=depth/10000
print(rgb.shape, rgb.dtype)
print(depth.shape, depth.dtype)

exit(0)
# Do your processing here
with open('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/randomStates/randomStates'+opt.number_of_experiment+'.csv') as csv_file:
    csv_reader = csv.reader(csv_file,delimiter=',')
    randomStarts=[]
    randomEnds=[]
    experimentNumber=[]
    labelFile=[]
    for row in csv_reader:
        currentRow=np.array([float(entry) for entry in row]+[0])
        randomStarts.append(currentRow[0:7])
        randomEnds.append(currentRow[7:-1])
        # experimentNumber.append(int(currentRow[-1]))
        experimentNumber.append(int(opt.number_of_experiment))
        labelFile.append(reduce((lambda x,y: x+'_'+y),row+['0']))


# dataSet = WCSpacesDatasetGPU(
#                     '/root/ctgan/wgangpfromctgan/ganwithsubmodels/ganwithsubmodels/data/datasetPaths.hdf5',
#                     totalClusters=0,
#                     currentCluster=0,
#                     opt=opt
#                 )
#
#
    def estimatePositionalEmbeddingComplete(states):
                    p=[]
                    for j in range(1,int(states.shape[1]+1)):
                        if isEven(j):
                            p.append(
                                np.array(
                                    states+
                                    np.sin(states*w_k(j,states.shape[1]))+
                                    np.sin(np.pi*w_k(j,states.shape[1])))
                            )
                        else:
                            p.append(
                                np.array(
                                    states+
                                    np.cos(states* w_k(j-1, states.shape[1]))+
                                    np.cos(np.pi * w_k(j-1, states.shape[1])))
                            )
                    return np.array(p)
    def isEven(number):
                    return True if number%2 ==0 else False

    def w_k(k,K):
                    return 10000**((-2*k)/K)
    def fitDataToAMatrix(datasetMatrix,dimensionOfCS):
                    zerosMatrix=np.zeros([32,32])
                    zerosMatrix[
                    :datasetMatrix.shape[0],:datasetMatrix.shape[1]
                    ]=datasetMatrix
                    return zerosMatrix
    for i in range(len(randomStarts)):
        # start_state=np.fromstring(opt.start_state,dtype=float,sep='_')
        # goal_state=np.fromstring(opt.goal_state,dtype=float,sep='_')
        start_state=randomStarts[i]
        goal_state=randomEnds[i]
        # imageId=int(opt.number_of_experiment)
        imageId=experimentNumber[i]
        stateLabels=np.concatenate([start_state,goal_state],axis=0)
        stateLabels=(stateLabels+np.pi)/(2*np.pi)
        currentEmbeddedEntries = estimatePositionalEmbeddingComplete(
                            np.expand_dims(
                                stateLabels,
                                axis=0)
                        )
        embeddedIndexLabels=fitDataToAMatrix(
                            currentEmbeddedEntries.squeeze(),7
                        )
# print(embeddedIndexLabels).cpu().numpy().cpu().numpy(.cpu().numpy().cpu().numpy())
# print("Before calling torch load")
        alphasBar=torch.load('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/alphas.pt')
        betas=torch.load('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/betas.pt')
# print("loaded parameters")
        with open('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/listOfObstaclePositions.csv') as csv_file_obstacles:
            csv_reader = csv.reader(csv_file_obstacles,delimiter=',')
            dataFromCsv=[]
            for row in csv_reader:
                dataFromCsv.append(row)
            positions=dataFromCsv[int(opt.number_of_experiment)]
            with Image.open('/root/db/imageColor_0.0_'+positions[0]+'_'+positions[1]+".png") as im:
                with Image.open('/root/db/imageDepth_0.0_'+positions[0]+'_'+positions[1]+".png") as dpth:
                    tensorImage=torch.transpose(
                        torch.transpose(
#                        torch.tensor(np.asarray(frame.astype('f'))),
                            torch.tensor(
                                np.array(im).astype(np.int16)

                            ),
                            2, 1
                        )
                        , 1, 0
                    )/255
                    tensorImage=F.interpolate(tensorImage.squeeze().unsqueeze(0),[resolution,resolution],mode='bilinear').squeeze(0)
                    tensorDepth = torch.tensor(
                        np.array(dpth).astype(np.int16)
                    ).unsqueeze(0)/10000
                    tensorDepth=F.interpolate(tensorDepth.squeeze().unsqueeze(0).unsqueeze(0),[resolution,resolution],mode='bilinear').squeeze(0)
                    tensorImages=torch.concat([tensorImage, tensorDepth], dim=0).unsqueeze(0)







        # tensorImages=torch.load('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/savedImagesTensors.pt').cuda()
# print("Here all good")
        # tensorImages.cuda()
        # SIZE_DEFAULT = 14
        # SIZE_LARGE =18
        # plt.rc("font", family="Roboto")  # controls default font
        # plt.rc("font", weight="normal")  # controls default font
        # plt.rc("font", size=SIZE_DEFAULT)  # controls default text sizes
        # plt.rc("axes", titlesize=SIZE_LARGE)  # fontsize of the axes title
        # plt.rc("axes", labelsize=SIZE_LARGE)  # fontsize of the x and y labels
        # plt.rc("xtick", labelsize=SIZE_DEFAULT)  # fontsize of the tick labels
        # plt.rc("ytick", labelsize=SIZE_DEFAULT)
        # fig,ax=plt.subplots(1)
        # ax.set_xlabel(r'Value encoding',fontsize=SIZE_LARGE)
        # ax.set_ylabel(r'Sequence index',fontsize=SIZE_LARGE)
        #
        # cax=ax.matshow(embeddedIndexLabels[0:14,0:14].T)
        # plt.gcf().colorbar(cax)
        # print(((embeddedIndexLabels+np.pi)/(2*np.pi))[:,0:10])
        # plt.savefig('/root/figure.png')
        # exit(0)
        modelInput=torch.cat(
                            [
                                tensorImages[
                                  0
                                ],
                                torch.tensor(embeddedIndexLabels).unsqueeze(0)
                            ],
                            axis=0
                        ).unsqueeze(0).cuda()
        # generator=torch.jit.load('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/generatorPath.pt')
        generator=torch.jit.load('/root/torchModel/multiwgangp/trainedSamplerModel/trainedModels/generatorBaxter.pt')
        generator.eval()
        generator.cuda()

        def estimateParemetersForGenerator(images,alphas,betas):
                # z=self.resize(images)
                # print(images.shape)
                z=images
                for i in range(z.shape[0]):
                    z[i]=torch.randn_like(z[i])*(1-alphas[0,10+i])+torch.sqrt(alphas[0,10+i])*z[i]
                # z=torch.randn_like(z[:,0:4])*(1-alphas[0,15])+torch.sqrt(alphas[0,15])*z[:,0:4]
                # z=torch.concatenate([z,images[:,4].unsqueeze(1)],axis=1)
                # fake_labels = torch.ones([z.size()[0], self.nGMMs, self.dimensionOfCS]).to(z)
                # print(z.shape)

                gmmParameters = generator(z.flatten(start_dim=1))
                return gmmParameters, gmmParameters,torch.zeros_like(
                    gmmParameters
                    ),torch.zeros_like(gmmParameters),z
# print(modelInput.shape)
# print(alphasBar.shape)
# print(betas.shape)
        def transformToStates(tensorData):
            # print(tensorData.shape)
            min = -np.pi
            max =np.pi
            states = []
            # for i in range(6,-1,-1):
            for i in range(7):
                states.append(tensorData[0,0:28,:].T.flatten()[i::7].detach().cpu().numpy())
            states=np.array(states).T
            states=states[np.sum(states,1)<0.99*7,:]
            states = states * (max - min) + min
            filteredStates=[]
            return states

        torch.cuda.synchronize()
        start_epoch = time.time()

        sizeOfBatch=5
        fakeLabel,_,_,_,_=estimateParemetersForGenerator(
            modelInput.repeat([sizeOfBatch,1,1,1])[:,0:4].to(torch.float),
                        alphasBar.cuda().unsqueeze(0).to(torch.float),
                        betas.cuda().unsqueeze(0).to(torch.float)
        )
        # print(fakeLabel[1,-1])
        # plt.imshow(torch.transpose(torch.transpose(fakeLabel[1],0,2),0,1).detach().cpu().numpy())
        # plt.savefig('/root/figure.png')
        # exit(0)

        torch.cuda.synchronize()
        end_epoch = time.time()
        def transformOutputOfGan(outputGan):
                currentStates=[]
                outputGan=outputGan.squeeze()
                k=0
                def isRowCloseToZero(row):
                    return torch.all(row<=-0.01).detach().cpu().numpy()
                def isRowInBoundary(row):
                    return torch.all((row<=1) & (row>=0)).detach().cpu().numpy()

                band=True
                while band:
                    if k>=outputGan.shape[0]:
                        band=False
                    if band:
                        band=band and not isRowCloseToZero(outputGan[k,:7])
                        if band and isRowInBoundary(outputGan[k,:7]):
                            # print('in boundary')
                            # print(outputGan[k,:7])
                            currentStates.append(outputGan[k,:7].cpu().detach().numpy())
                    k=k+1
                # print((np.array(currentStates)*2*np.pi)-np.pi
# )
                return (np.array(currentStates)*2*np.pi)-np.pi


        elapsed = end_epoch - start_epoch
        print(elapsed)
        currentK=0;
        # outpuStates=transformOutputOfGan(fakeLabel[currentK])
        outpuStates=transformToStates(fakeLabel[currentK])
        print(outpuStates.shape)
        while(outpuStates.shape[0]==0):
            currentK=currentK+1
            outpuStates=transformOutputOfGan(fakeLabel[currentK])
        for k in range(currentK+1,sizeOfBatch):
            transformedData=transformOutputOfGan(fakeLabel[k])
            if transformedData.shape[0]>0:
                np.concatenate([outpuStates,transformedData],axis=0)


# print(fakeLabel)
# print('Filtered ')
# print(outpuStates)
        # if(len(outpuStates)>0):
        #     np.savetxt('/root/waypoints'+labelFile[i]+'.csv',outpuStates,delimiter=',')
# print(elapsed)
# print(transformOutputOfGan(fakeLabel))
