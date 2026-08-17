import React from 'react'
import fastImage from '../../images/fastapi.png'

const Technology = () => {
    // Using text labels instead of missing images to be safe
    const technologyList = [
        {
            img: fastImage,
            description: "FastAPI: Backend Framework",
            label: "FastAPI"
        },
        {
            label: "spaCy",
            description: "spaCy: NLP & Entity Recognition"
        },
        {
            label: "Sentence-BERT",
            description: "Sentence-BERT: Semantic Matching"
        },
        {
            label: "React",
            description: "React: Frontend Framework"
        },
    ];
    
    return (
        <div className='mx-10 my-20 md:m-20 flex justify-center flex-col items-center'>
            <h1 className='text-5xl font-bold text-center'>Technology</h1>
            <div className='grid grid-cols-2 md:grid-cols-4 gap-10 md:w-[60%] mt-14'>
                {technologyList.map((technology, index) => (
                    <div key={index} className="flex items-center justify-center flex-col">
                        {technology.img ? (
                            <img src={technology.img} alt={technology.label} className='w-24 h-24' />
                        ) : (
                            <div className='w-24 h-24 flex items-center justify-center bg-blue-100 rounded-lg text-blue-700 font-bold text-lg'>
                                {technology.label}
                            </div>
                        )}
                        <div className="text-center mt-2 text-slate-600 px-2">{technology.description}</div>
                    </div>
                ))}
            </div>
        </div>
    )
}

export default Technology