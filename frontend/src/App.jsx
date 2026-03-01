import React, { useState, useEffect } from 'react'
import axios from 'axios'
import { motion, AnimatePresence } from 'framer-motion'
import { Sparkles, Play, Plus, Clock, Download, ChevronRight, CheckCircle2, AlertCircle, Loader2, Trash2 } from 'lucide-react'
import * as Progress from '@radix-ui/react-progress'

const App = () => {
    const [topic, setTopic] = useState('')
    const [projects, setProjects] = useState([])
    const [loading, setLoading] = useState(false)

    const fetchProjects = async () => {
        try {
            const res = await axios.get('/api/v1/projects/')
            setProjects(res.data)
        } catch (err) {
            console.error("Failed to fetch projects", err)
        }
    }

    useEffect(() => {
        fetchProjects()
        const interval = setInterval(fetchProjects, 5000)
        return () => clearInterval(interval)
    }, [])

    const handleCreate = async (e) => {
        e.preventDefault()
        if (!topic) return
        setLoading(true)
        try {
            await axios.post(`/api/v1/projects/?topic=${encodeURIComponent(topic)}`)
            setTopic('')
            fetchProjects()
        } catch (err) {
            console.error("Failed to create project", err)
        } finally {
            setLoading(false)
        }
    }

    const handleDelete = async (id) => {
        if (!confirm("Are you sure you want to delete this project?")) return
        try {
            await axios.delete(`/api/v1/projects/${id}`)
            fetchProjects()
        } catch (err) {
            console.error("Failed to delete project", err)
        }
    }

    return (
        <div className="min-h-screen p-8 lg:p-16">
            {/* Hero Section */}
            <header className="max-w-4xl mx-auto text-center mb-24">
                <motion.div
                    initial={{ opacity: 0, y: 20 }}
                    animate={{ opacity: 1, y: 0 }}
                    className="brand text-5xl lg:text-8xl font-black mb-6 tracking-tighter"
                >
                    <span className="brand-shimmer">EDUNYX</span>
                    <span className="ml-4 text-indigo-500">AI</span>
                </motion.div>
                <p className="text-slate-400 text-lg lg:text-2xl font-medium max-w-2xl mx-auto leading-relaxed">
                    Transform your ideas into <span className="text-indigo-400">vibrant educational experiences</span> with high-performance AI generation.
                </p>

                <form onSubmit={handleCreate} className="mt-16 flex flex-col md:flex-row gap-4 p-4 glass-card max-w-2xl mx-auto ring-1 ring-white/10 shadow-2xl">
                    <input
                        type="text"
                        placeholder="What do you want to teach today?"
                        className="flex-1 bg-transparent border-none focus:ring-0 px-6 py-4 text-lg"
                        value={topic}
                        onChange={(e) => setTopic(e.target.value)}
                    />
                    <button
                        type="submit"
                        disabled={loading}
                        className="btn-primary"
                    >
                        {loading ? <Loader2 className="animate-spin w-5 h-5" /> : <Sparkles className="w-6 h-6 text-indigo-200" />}
                        <span className="text-lg">Generate Video</span>
                    </button>
                </form>
            </header>

            {/* Projects Grid */}
            <main className="max-w-7xl mx-auto mt-16">
                <div className="flex items-center justify-between mb-12">
                    <h2 className="text-3xl font-black flex items-center gap-3 font-outfit">
                        <Clock className="text-indigo-400 w-8 h-8" /> Recent Projects
                    </h2>
                </div>

                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-10 lg:gap-14">
                    <AnimatePresence>
                        {projects.map((project) => (
                            <ProjectCard key={project.id} project={project} onDelete={() => handleDelete(project.id)} />
                        ))}
                    </AnimatePresence>
                </div>
            </main>
        </div>
    )
}

const ProjectCard = ({ project, onDelete }) => {
    const statusColors = {
        pending: 'text-yellow-400',
        analyzing: 'text-blue-400',
        awaiting_confirmation: 'text-indigo-400',
        scripting: 'text-purple-400',
        generating_media: 'text-pink-400',
        composing: 'text-orange-400',
        completed: 'text-green-400',
        failed: 'text-red-400'
    }

    const getProgress = (status) => {
        const map = {
            pending: 0,
            analyzing: 15,
            awaiting_confirmation: 30,
            scripting: 50,
            generating_media: 75,
            composing: 90,
            completed: 100,
            failed: 0
        }
        return map[status] || 0
    }

    return (
        <motion.div
            layout
            initial={{ opacity: 0, scale: 0.95 }}
            animate={{ opacity: 1, scale: 1 }}
            exit={{ opacity: 0, scale: 0.95 }}
            className="glass-card p-10 border group hover:border-indigo-500/50 transition-all cursor-pointer relative"
        >
            <button
                onClick={(e) => { e.stopPropagation(); onDelete(); }}
                className="absolute top-6 right-6 p-2 text-slate-500 hover:text-red-400 opacity-0 group-hover:opacity-100 transition-opacity"
                title="Delete Project"
            >
                <Trash2 className="w-5 h-5" />
            </button>

            <div className="flex justify-between items-start mb-8">
                <div className={`text-xs font-black uppercase tracking-[0.25em] ${statusColors[project.status] || 'text-slate-500'}`}>
                    {project.status.replace('_', ' ')}
                </div>
                <div className="bg-white/5 rounded-full p-3 group-hover:bg-indigo-500/20 transition-colors">
                    <Play className="w-5 h-5 text-slate-300 group-hover:text-indigo-400" />
                </div>
            </div>

            <h3 className="text-2xl font-black mb-4 line-clamp-2 leading-tight font-outfit">{project.topic}</h3>
            <p className="text-slate-400 text-sm mb-8 font-medium">Format: {project.format.replace('_', ' ')}</p>

            <div className="space-y-5">
                <div className="flex justify-between text-xs font-bold text-slate-500 uppercase tracking-wider">
                    <span>Overall Progress:</span>
                    <span>{getProgress(project.status)}%</span>
                </div>
                <Progress.Root className="relative overflow-hidden bg-white/5 rounded-full h-2 w-full">
                    <Progress.Indicator
                        className="bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500 h-full w-full transition-transform duration-[800ms] ease-[cubic-bezier(0.65, 0, 0.35, 1)]"
                        style={{ transform: `translateX(-${100 - getProgress(project.status)}%)` }}
                    />
                </Progress.Root>
            </div>

            <div className="mt-10 pt-8 border-t border-white/5 flex items-center justify-between opacity-60 group-hover:opacity-100 transition-opacity">
                <button className="text-slate-400 hover:text-white flex items-center gap-2 text-sm font-bold uppercase tracking-wide">
                    <Download className="w-4 h-4" /> Assets
                </button>
                <button className="text-indigo-400 hover:text-indigo-300 flex items-center gap-1 text-sm font-bold uppercase tracking-wide">
                    View Project <ChevronRight className="w-5 h-5" />
                </button>
            </div>
        </motion.div>
    )
}

export default App
