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
  Card,
  CardBody,
  CardHeader,
  Text,
  Badge,
  SimpleGrid,
  useToast,
  Divider,
  Alert,
  AlertIcon,
  CheckboxGroup,
  Checkbox,
  Spinner,
} from '@chakra-ui/react'
import { useState } from 'react'
import { FaBrain, FaRocket } from 'react-icons/fa'

interface RecommendedStyle {
  style_name: string
  description: string
  reasoning: string
  key_characteristics: string[]
}

interface GeneratedContent {
  [platform: string]: {
    content: {
      optimized_content: string
      hashtags?: string[]
      character_count?: number
      hook?: string
    }
    style_used: {
      style_name: string
      description: string
    }
  }
}

export default function ContentGenerate() {
  const [phase, setPhase] = useState<'input' | 'styles' | 'content'>('input')
  const [isLoading, setIsLoading] = useState(false)
  const toast = useToast()

  // Phase 1 - Goal Input
  const [contentGoal, setContentGoal] = useState('')
  const [contentBrief, setContentBrief] = useState('')
  const [targetPlatform, setTargetPlatform] = useState('twitter')
  const [contentType, setContentType] = useState('social_post')

  // Phase 2 - Style Recommendations
  const [contentId, setContentId] = useState<number | null>(null)
  const [recommendedStyles, setRecommendedStyles] = useState<RecommendedStyle[]>([])
  const [selectedStyleIndex, setSelectedStyleIndex] = useState<number | null>(null)
  const [selectedPlatforms, setSelectedPlatforms] = useState<string[]>(['twitter'])

  // Phase 3 - Generated Content
  const [generatedContent, setGeneratedContent] = useState<GeneratedContent>({})

  const analyzeGoal = async () => {
    setIsLoading(true)
    try {
      const response = await fetch('http://localhost:8001/api/v1/companies/1/content/analyze-goal', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          content_goal: contentGoal,
          target_platform: targetPlatform,
          content_type: contentType,
          content_brief: contentBrief,
        }),
      })

      if (response.ok) {
        const result = await response.json()
        setContentId(result.content_id)
        setRecommendedStyles(result.recommended_styles.recommended_styles)
        setPhase('styles')
        toast({
          title: 'Goal Analysis Complete!',
          description: 'AI has recommended 3 optimal content styles',
          status: 'success',
          duration: 3000,
        })
      } else {
        throw new Error('Analysis failed')
      }
    } catch (error) {
      toast({
        title: 'Analysis Failed',
        description: 'Please try again',
        status: 'error',
        duration: 5000,
      })
    } finally {
      setIsLoading(false)
    }
  }

  const generateContent = async () => {
    if (selectedStyleIndex === null) {
      toast({
        title: 'Please select a style',
        status: 'warning',
        duration: 3000,
      })
      return
    }

    setIsLoading(true)
    try {
      const response = await fetch('http://localhost:8001/api/v1/companies/1/content/generate', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          content_id: contentId,
          selected_style_index: selectedStyleIndex,
          target_platforms: selectedPlatforms,
        }),
      })

      if (response.ok) {
        const result = await response.json()
        setGeneratedContent(result.generated_content)
        setPhase('content')
        toast({
          title: 'Content Generated!',
          description: 'AI has created platform-optimized content',
          status: 'success',
          duration: 3000,
        })
      } else {
        throw new Error('Generation failed')
      }
    } catch (error) {
      toast({
        title: 'Generation Failed',
        description: 'Please try again',
        status: 'error',
        duration: 5000,
      })
    } finally {
      setIsLoading(false)
    }
  }

  const startOver = () => {
    setPhase('input')
    setContentGoal('')
    setContentBrief('')
    setRecommendedStyles([])
    setSelectedStyleIndex(null)
    setGeneratedContent({})
  }

  return (
    <Container maxW="container.xl" py={8}>
      <VStack spacing={8} align="stretch">
        <HStack justify="space-between">
          <Heading size="lg">AI Content Generation</Heading>
          <Button onClick={startOver} variant="outline">
            Start Over
          </Button>
        </HStack>

        {/* Progress Indicator */}
        <HStack spacing={4} justify="center">
          <HStack>
            <Badge colorScheme={phase === 'input' ? 'blue' : 'gray'}>
              1. Goal Input
            </Badge>
            <FaBrain color={phase === 'input' ? '#3182CE' : '#A0AEC0'} />
          </HStack>
          <Text>→</Text>
          <HStack>
            <Badge colorScheme={phase === 'styles' ? 'blue' : 'gray'}>
              2. AI Style Analysis
            </Badge>
            <FaBrain color={phase === 'styles' ? '#3182CE' : '#A0AEC0'} />
          </HStack>
          <Text>→</Text>
          <HStack>
            <Badge colorScheme={phase === 'content' ? 'blue' : 'gray'}>
              3. Content Generation
            </Badge>
            <FaRocket color={phase === 'content' ? '#3182CE' : '#A0AEC0'} />
          </HStack>
        </HStack>

        {/* Phase 1: Goal Input */}
        {phase === 'input' && (
          <Card>
            <CardHeader>
              <Heading size="md">Phase 1: Content Goal & Brief</Heading>
            </CardHeader>
            <CardBody>
              <VStack spacing={4}>
                <FormControl isRequired>
                  <FormLabel>Content Goal</FormLabel>
                  <Input
                    value={contentGoal}
                    onChange={(e) => setContentGoal(e.target.value)}
                    placeholder="e.g., increase brand awareness and engagement"
                  />
                </FormControl>

                <FormControl isRequired>
                  <FormLabel>Content Brief</FormLabel>
                  <Textarea
                    value={contentBrief}
                    onChange={(e) => setContentBrief(e.target.value)}
                    placeholder="Describe what you want to promote or communicate..."
                    rows={4}
                  />
                </FormControl>

                <HStack w="full">
                  <FormControl>
                    <FormLabel>Target Platform</FormLabel>
                    <Select
                      value={targetPlatform}
                      onChange={(e) => setTargetPlatform(e.target.value)}
                    >
                      <option value="twitter">Twitter</option>
                      <option value="linkedin">LinkedIn</option>
                      <option value="facebook">Facebook</option>
                    </Select>
                  </FormControl>

                  <FormControl>
                    <FormLabel>Content Type</FormLabel>
                    <Select
                      value={contentType}
                      onChange={(e) => setContentType(e.target.value)}
                    >
                      <option value="social_post">Social Post</option>
                      <option value="blog_article">Blog Article</option>
                      <option value="ad_copy">Ad Copy</option>
                    </Select>
                  </FormControl>
                </HStack>

                <Button
                  colorScheme="blue"
                  onClick={analyzeGoal}
                  isLoading={isLoading}
                  loadingText="AI Analyzing..."
                  size="lg"
                  w="full"
                >
                  Analyze Goal & Recommend Styles
                </Button>
              </VStack>
            </CardBody>
          </Card>
        )}

        {/* Phase 2: Style Recommendations */}
        {phase === 'styles' && (
          <VStack spacing={6}>
            <Alert status="success">
              <AlertIcon />
              AI has analyzed your goal and recommended 3 optimal content styles!
            </Alert>

            <SimpleGrid columns={{ base: 1, md: 3 }} spacing={6} w="full">
              {recommendedStyles.map((style, index) => (
                <Card
                  key={index}
                  cursor="pointer"
                  border={selectedStyleIndex === index ? '2px solid' : '1px solid'}
                  borderColor={selectedStyleIndex === index ? 'blue.500' : 'gray.200'}
                  onClick={() => setSelectedStyleIndex(index)}
                  _hover={{ shadow: 'md' }}
                >
                  <CardBody>
                    <VStack align="start" spacing={3}>
                      <HStack justify="space-between" w="full">
                        <Heading size="sm">{style.style_name}</Heading>
                        {selectedStyleIndex === index && (
                          <Badge colorScheme="blue">Selected</Badge>
                        )}
                      </HStack>
                      <Text fontSize="sm" color="gray.600">
                        {style.description}
                      </Text>
                      <Text fontSize="sm" fontWeight="medium">
                        Why this works: {style.reasoning}
                      </Text>
                      <HStack wrap="wrap">
                        {style.key_characteristics.map((char, i) => (
                          <Badge key={i} variant="outline" fontSize="xs">
                            {char}
                          </Badge>
                        ))}
                      </HStack>
                    </VStack>
                  </CardBody>
                </Card>
              ))}
            </SimpleGrid>

            <Card w="full">
              <CardBody>
                <VStack spacing={4}>
                  <FormControl>
                    <FormLabel>Generate Content For:</FormLabel>
                    <CheckboxGroup
                      value={selectedPlatforms}
                      onChange={(values) => setSelectedPlatforms(values as string[])}
                    >
                      <HStack>
                        <Checkbox value="twitter">Twitter</Checkbox>
                        <Checkbox value="linkedin">LinkedIn</Checkbox>
                        <Checkbox value="facebook">Facebook</Checkbox>
                      </HStack>
                    </CheckboxGroup>
                  </FormControl>

                  <Button
                    colorScheme="blue"
                    onClick={generateContent}
                    isLoading={isLoading}
                    loadingText="AI Generating..."
                    size="lg"
                    isDisabled={selectedStyleIndex === null}
                  >
                    Generate Platform-Optimized Content
                  </Button>
                </VStack>
              </CardBody>
            </Card>
          </VStack>
        )}

        {/* Phase 3: Generated Content */}
        {phase === 'content' && (
          <VStack spacing={6}>
            <Alert status="success">
              <AlertIcon />
              Content generated successfully using AI-recommended style!
            </Alert>

            <SimpleGrid columns={{ base: 1, lg: 2 }} spacing={6} w="full">
              {Object.entries(generatedContent).map(([platform, data]) => (
                <Card key={platform}>
                  <CardHeader>
                    <HStack justify="space-between">
                      <Heading size="md" textTransform="capitalize">
                        {platform}
                      </Heading>
                      <Badge colorScheme="blue">
                        {data.style_used.style_name}
                      </Badge>
                    </HStack>
                  </CardHeader>
                  <CardBody>
                    <VStack align="start" spacing={3}>
                      <Box p={4} bg="gray.50" rounded="md" w="full">
                        <Text>{data.content.optimized_content}</Text>
                      </Box>

                      {data.content.hashtags && (
                        <HStack wrap="wrap">
                          <Text fontSize="sm" fontWeight="medium">Hashtags:</Text>
                          {data.content.hashtags.map((tag, i) => (
                            <Badge key={i} colorScheme="blue" variant="outline">
                              {tag}
                            </Badge>
                          ))}
                        </HStack>
                      )}

                      {data.content.character_count && (
                        <Text fontSize="sm" color="gray.600">
                          Characters: {data.content.character_count}
                        </Text>
                      )}

                      <Button size="sm" colorScheme="green" w="full">
                        Copy to Clipboard
                      </Button>
                    </VStack>
                  </CardBody>
                </Card>
              ))}
            </SimpleGrid>

            <Button colorScheme="blue" size="lg" onClick={startOver}>
              Generate More Content
            </Button>
          </VStack>
        )}
      </VStack>
    </Container>
  )
}