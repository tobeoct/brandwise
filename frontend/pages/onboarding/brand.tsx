import {
  Box,
  Container,
  Heading,
  VStack,
  HStack,
  Button,
  FormControl,
  FormLabel,
  Input,
  Textarea,
  Select,
  CheckboxGroup,
  Checkbox,
  Progress,
  useToast,
  Card,
  CardBody,
  Text,
} from '@chakra-ui/react'
import { useState, useEffect } from 'react'
import { useRouter } from 'next/router'

const steps = [
  'Company Info',
  'Target Audience',
  'Brand Voice',
  'Core Messages',
  'Guidelines',
  'Content Goals'
]

export default function BrandOnboarding() {
  const [currentStep, setCurrentStep] = useState(0)
  const [isLoading, setIsLoading] = useState(false)
  const [isLoadingProfile, setIsLoadingProfile] = useState(true)
  const toast = useToast()
  const router = useRouter()

  // Form data
  const [formData, setFormData] = useState({
    companyName: 'Demo Company',
    industry: 'Technology',
    targetAudience: '',
    brandVoice: 'professional',
    coreMessages: [''],
    communicationGuidelines: '',
    contentGoals: []
  })

  // Load existing brand profile if available
  useEffect(() => {
    const loadBrandProfile = async () => {
      try {
        const response = await fetch('http://localhost:8001/api/v1/companies/1/brand-profile')
        if (response.ok) {
          const profile = await response.json()
          setFormData(prev => ({
            ...prev,
            targetAudience: profile.target_audience || '',
            brandVoice: profile.brand_voice || 'professional',
            coreMessages: profile.core_messages?.length ? profile.core_messages : [''],
            communicationGuidelines: profile.communication_guidelines || '',
            contentGoals: profile.content_goals || []
          }))
          toast({
            title: 'Existing profile loaded',
            description: 'Your current brand profile has been loaded',
            status: 'info',
            duration: 3000,
          })
        }
      } catch (error) {
        console.log('No existing brand profile found')
      } finally {
        setIsLoadingProfile(false)
      }
    }

    loadBrandProfile()
  }, [])

  const updateFormData = (field: string, value: any) => {
    setFormData(prev => ({ ...prev, [field]: value }))
  }

  const addCoreMessage = () => {
    updateFormData('coreMessages', [...formData.coreMessages, ''])
  }

  const updateCoreMessage = (index: number, value: string) => {
    const updated = [...formData.coreMessages]
    updated[index] = value
    updateFormData('coreMessages', updated)
  }

  const removeCoreMessage = (index: number) => {
    const updated = formData.coreMessages.filter((_, i) => i !== index)
    updateFormData('coreMessages', updated)
  }

  const nextStep = () => {
    if (currentStep < steps.length - 1) {
      setCurrentStep(currentStep + 1)
    }
  }

  const prevStep = () => {
    if (currentStep > 0) {
      setCurrentStep(currentStep - 1)
    }
  }

  const submitForm = async () => {
    setIsLoading(true)
    try {
      const response = await fetch('http://localhost:8001/api/v1/companies/1/brand-onboarding', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          target_audience: formData.targetAudience,
          brand_voice: formData.brandVoice,
          core_messages: formData.coreMessages.filter(msg => msg.trim()),
          communication_guidelines: formData.communicationGuidelines,
          content_goals: formData.contentGoals,
        }),
      })

      if (response.ok) {
        const result = await response.json()
        toast({
          title: 'Brand profile created!',
          description: `AI Assistant ID: ${result.assistant_id}`,
          status: 'success',
          duration: 5000,
        })
        router.push('/dashboard')
      } else {
        throw new Error('Failed to create brand profile')
      }
    } catch (error) {
      toast({
        title: 'Error',
        description: 'Failed to create brand profile',
        status: 'error',
        duration: 5000,
      })
    } finally {
      setIsLoading(false)
    }
  }

  const renderStep = () => {
    switch (currentStep) {
      case 0:
        return (
          <VStack spacing={4}>
            <FormControl>
              <FormLabel>Company Name</FormLabel>
              <Input
                value={formData.companyName}
                onChange={(e) => updateFormData('companyName', e.target.value)}
                isReadOnly
              />
            </FormControl>
            <FormControl>
              <FormLabel>Industry</FormLabel>
              <Input
                value={formData.industry}
                onChange={(e) => updateFormData('industry', e.target.value)}
                isReadOnly
              />
            </FormControl>
          </VStack>
        )

      case 1:
        return (
          <VStack spacing={4}>
            <FormControl isRequired>
              <FormLabel>Target Audience</FormLabel>
              <Textarea
                value={formData.targetAudience}
                onChange={(e) => updateFormData('targetAudience', e.target.value)}
                placeholder="Describe your target audience (demographics, interests, pain points...)"
                rows={4}
              />
            </FormControl>
          </VStack>
        )

      case 2:
        return (
          <VStack spacing={4}>
            <FormControl isRequired>
              <FormLabel>Brand Voice</FormLabel>
              <Select
                value={formData.brandVoice}
                onChange={(e) => updateFormData('brandVoice', e.target.value)}
              >
                <option value="professional">Professional</option>
                <option value="casual">Casual</option>
                <option value="friendly">Friendly</option>
                <option value="authoritative">Authoritative</option>
                <option value="technical">Technical</option>
              </Select>
            </FormControl>
          </VStack>
        )

      case 3:
        return (
          <VStack spacing={4}>
            <Text>Core Messages (3-5 key messages)</Text>
            {formData.coreMessages.map((message, index) => (
              <HStack key={index} w="full">
                <Input
                  value={message}
                  onChange={(e) => updateCoreMessage(index, e.target.value)}
                  placeholder={`Core message ${index + 1}`}
                />
                {formData.coreMessages.length > 1 && (
                  <Button size="sm" onClick={() => removeCoreMessage(index)}>
                    Remove
                  </Button>
                )}
              </HStack>
            ))}
            <Button size="sm" onClick={addCoreMessage}>
              Add Message
            </Button>
          </VStack>
        )

      case 4:
        return (
          <VStack spacing={4}>
            <FormControl isRequired>
              <FormLabel>Communication Guidelines</FormLabel>
              <Textarea
                value={formData.communicationGuidelines}
                onChange={(e) => updateFormData('communicationGuidelines', e.target.value)}
                placeholder="Do's and don'ts for communication (e.g., Always be helpful, Never use jargon...)"
                rows={4}
              />
            </FormControl>
          </VStack>
        )

      case 5:
        return (
          <VStack spacing={4}>
            <FormControl>
              <FormLabel>Content Goals</FormLabel>
              <CheckboxGroup
                value={formData.contentGoals}
                onChange={(values) => updateFormData('contentGoals', values)}
              >
                <VStack align="start">
                  <Checkbox value="awareness">Brand Awareness</Checkbox>
                  <Checkbox value="engagement">Engagement</Checkbox>
                  <Checkbox value="leads">Lead Generation</Checkbox>
                  <Checkbox value="education">Education</Checkbox>
                  <Checkbox value="conversion">Conversion</Checkbox>
                </VStack>
              </CheckboxGroup>
            </FormControl>
          </VStack>
        )

      default:
        return null
    }
  }

  return (
    <Container maxW="2xl" py={8}>
      <VStack spacing={8}>
        <Heading size="lg">Brand Onboarding</Heading>

        <Progress
          value={(currentStep + 1) / steps.length * 100}
          colorScheme="blue"
          w="full"
          rounded="full"
        />

        <Text color="gray.600">
          Step {currentStep + 1} of {steps.length}: {steps[currentStep]}
        </Text>

        <Card w="full">
          <CardBody>
            {renderStep()}
          </CardBody>
        </Card>

        <HStack justify="space-between" w="full">
          <Button
            onClick={prevStep}
            isDisabled={currentStep === 0}
            variant="outline"
          >
            Previous
          </Button>

          {currentStep === steps.length - 1 ? (
            <Button
              onClick={submitForm}
              colorScheme="blue"
              isLoading={isLoading}
              loadingText="Creating..."
            >
              Create Brand Profile
            </Button>
          ) : (
            <Button onClick={nextStep} colorScheme="blue">
              Next
            </Button>
          )}
        </HStack>
      </VStack>
    </Container>
  )
}