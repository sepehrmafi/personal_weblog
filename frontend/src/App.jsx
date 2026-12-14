import { useEffect } from 'react'
import {
  ArrowDown, ArrowLeft, ArrowRight, ArrowUpLeft, ArrowUpRight, Atom, BookOpen, BriefcaseBusiness,
  CalendarDays, CodeXml, Download, GitBranch, GraduationCap, Languages, Layers3, Link2,
  Mail, MapPin, Search, Terminal, Timer,
} from 'lucide-react'
import {
  Link, NavLink, Route, Routes, useLocation, useParams, useSearchParams,
} from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { formatDate, formatNumber, useApi } from './api'
import { copy, english, locale, routePrefix, siteBase } from './locale'

const portrait = `${import.meta.env.BASE_URL}images/sepehr.webp`
const defaultName = copy.name
const ForwardArrow = english ? ArrowRight : ArrowLeft
const BackArrow = english ? ArrowLeft : ArrowRight
const ExternalArrow = english ? ArrowUpRight : ArrowUpLeft

function usePageTitle(title) {
  useEffect(() => {
    document.title = title
  }, [title])
}

function ScrollToPage() {
  const { pathname } = useLocation()
  useEffect(() => {
    window.scrollTo(0, 0)
    document.getElementById('main')?.focus({ preventScroll: true })
  }, [pathname])
  return null
}

function Brand({ name }) {
  return (
    <Link className="brand" to="/" aria-label={copy.brandLabel(name)}>
      <span className="brand-mark"><CodeXml size={21} aria-hidden="true" /></span>
      <span>{name}</span>
    </Link>
  )
}

function Layout({ profile, children }) {
  const { pathname, search, hash } = useLocation()
  const base = siteBase.replace(/\/$/, '')
  const currentPrefix = routePrefix ? `/${routePrefix}` : ''
  const alternatePrefix = english ? '/fa' : ''
  const skipHref = `${base}${currentPrefix}${pathname}${search}#main`
  const languageHref = `${base}${alternatePrefix}${pathname}${search}${hash}`
  const name = profile?.name || defaultName
  return (
    <>
      <a className="skip-link" href={skipHref}>{copy.skip}</a>
      <header className="site-header">
        <div className="wrap header-inner">
          <Brand name={name} />
          <nav className="site-nav" aria-label={copy.mainNavigation}>
            <NavLink to="/" end>{copy.home}</NavLink>
            <NavLink to="/blog/">{copy.blog}</NavLink>
            <NavLink to="/resume/">{copy.resume}</NavLink>
          </nav>
          <a className="button button-outline language-switch" href={languageHref}
            lang={english ? 'fa' : 'en'} hrefLang={english ? 'fa' : 'en'}>
            {english ? 'فارسی' : 'English'}
          </a>
        </div>
      </header>
      <main id="main" tabIndex={-1}>{children}</main>
      <footer className="site-footer">
        <div className="wrap footer-inner">
          <Brand name={name} />
          <nav aria-label={copy.footerNavigation}>
            <Link to="/blog/">{copy.blog}</Link>
            <Link to="/resume/">{copy.resume}</Link>
          </nav>
          <span className="copyright">© {new Intl.DateTimeFormat(locale, { year: 'numeric' }).format(new Date())}</span>
        </div>
      </footer>
    </>
  )
}

function Portrait({ name }) {
  return (
    <div className="portrait-stage">
      <div className="portrait-glass" aria-hidden="true" />
      <div className="portrait-frame">
        <img src={portrait} alt={name} width="760" height="876" fetchPriority="high" />
      </div>
    </div>
  )
}

function Cover({ kind, label, large = false }) {
  const Icon = kind === 'react' ? Atom : kind === 'architecture' ? Layers3 : Terminal
  return (
    <div className={`cover cover-${kind}${large ? ' cover-large' : ''}`} dir="ltr" aria-hidden="true">
      <span className="cover-label">{label}</span>
      <span className="cover-grid" />
      <span className="cover-disc" />
      <span className="cover-disc cover-disc-outer" />
      <span className="cover-symbol"><Icon size={large ? 74 : 44} strokeWidth={1.35} /></span>
    </div>
  )
}

function PostMeta({ post }) {
  return (
    <div className="post-meta">
      <span><CalendarDays size={14} /><time dateTime={post.published_at}>{formatDate(post.published_at)}</time></span>
      <span><Timer size={15} /> {copy.readingTime(formatNumber(post.reading_minutes))}</span>
    </div>
  )
}

function PostCard({ post }) {
  return (
    <article className="post-card">
      <Link className="post-link" to={`/blog/${post.slug}/`}>
        <Cover kind={post.cover} label={post.category.cover_label} />
        <div className="post-content">
          <span className="post-category">{post.category.name}</span>
          <h3>{post.title}</h3>
          <p>{post.excerpt}</p>
          <div className="post-bottom">
            <PostMeta post={post} />
            <span className="post-arrow"><ExternalArrow size={18} /></span>
          </div>
        </div>
      </Link>
    </article>
  )
}

function PostList({ posts, loading, error, empty = copy.noPosts }) {
  if (loading) return <p className="status" role="status">{copy.loadingPosts}</p>
  if (error !== null) return <p className="status" role="alert">{copy.postsError}</p>
  if (!posts?.length) return <p className="status">{empty}</p>
  return <div className="posts-grid">{posts.map(post => <PostCard key={post.slug} post={post} />)}</div>
}

function Home({ profile }) {
  const { data, loading, error } = useApi('/api/posts/?limit=3')
  const name = profile?.name || defaultName
  const featuredSkills = profile?.skills.slice(0, 5) || []
  const featuredProjects = profile?.projects.slice(0, 3) || []
  usePageTitle(`${name} | ${copy.siteTitle}`)
  return (
    <>
      <section className="hero">
        <div className="wrap hero-inner">
          <div className="hero-copy">
            <p className="role"><span aria-hidden="true" />{profile?.role || copy.defaultRole}</p>
            <h1>{name}<span>.</span></h1>
            <p className="hero-intro">
              {profile?.intro || copy.defaultIntro}
            </p>
            <div className="hero-actions">
              <Link className="button button-primary" to="/blog/"><BookOpen size={18} /> {copy.readBlog} <ForwardArrow size={18} /></Link>
              <Link className="button button-outline" to="/resume/">{copy.about} <ExternalArrow size={17} /></Link>
            </div>
            {!!featuredSkills.length && (
              <ul className="hero-skills" aria-label={copy.technologies}>
                {featuredSkills.map(skill => <li key={skill} dir="auto">{skill}</li>)}
              </ul>
            )}
            <a className="scroll-link" href={`${siteBase}${routePrefix ? `${routePrefix}/` : ''}#latest`}><ArrowDown size={16} /> {copy.latest}</a>
          </div>
          <Portrait name={name} />
        </div>
      </section>

      <section className="latest" id="latest">
        <div className="wrap">
          <div className="section-head">
            <h2>{copy.latest}<span>.</span></h2>
            <Link className="button button-outline" to="/blog/">{copy.allPosts} <ForwardArrow size={17} /></Link>
          </div>
          <PostList posts={data?.posts} loading={loading} error={error} />
        </div>
      </section>

      {!!featuredProjects.length && (
        <section className="featured-projects">
          <div className="wrap">
            <div className="section-head">
              <h2>{copy.featuredProjects}<span>.</span></h2>
              <Link className="button button-outline" to="/resume/">{copy.viewResume} <ForwardArrow size={17} /></Link>
            </div>
            <div className="projects-grid">
              {featuredProjects.map(project => (
                <article className="project-card" key={project.id}>
                  <Layers3 size={21} aria-hidden="true" />
                  <h3><bdi>{project.title}</bdi></h3>
                  {project.description && <p dir="auto">{project.description}</p>}
                </article>
              ))}
            </div>
          </div>
        </section>
      )}
    </>
  )
}

function Archive({ name }) {
  const [params, setParams] = useSearchParams()
  const query = params.get('q') || ''
  const category = params.get('category') || ''
  const { data, error, loading } = useApi(`/api/posts/?${new URLSearchParams({ q: query, category })}`)
  const { data: categories } = useApi('/api/categories/')

  usePageTitle(`${copy.blog} | ${name}`)

  function changeFilter(key, value) {
    const next = new URLSearchParams(params)
    if (value) next.set(key, value)
    else next.delete(key)
    setParams(next, { replace: key === 'q' })
  }

  return (
    <section className="wrap inner-page archive">
      <div className="page-head">
        <p className="section-label"><BookOpen size={16} /> {copy.techNotes}</p>
        <h1>{copy.blog}<span>.</span></h1>
        <p>{copy.archiveIntro}</p>
      </div>
      <div className="archive-tools">
        <div className="filter-list" aria-label={copy.categories}>
          <button className="filter" aria-pressed={!category} onClick={() => changeFilter('category', '')}>{copy.all}</button>
          {categories?.map(item => (
            <button className="filter" key={item.slug} aria-pressed={category === item.slug}
              onClick={() => changeFilter('category', item.slug)}>{item.name}</button>
          ))}
        </div>
        <label className="search">
          <Search size={18} aria-hidden="true" />
          <input aria-label={copy.search} type="search" value={query} maxLength={120}
            placeholder={copy.search} onChange={event => changeFilter('q', event.target.value)} />
        </label>
      </div>
      <PostList posts={data?.posts} loading={loading} error={error}
        empty={query || category ? copy.noMatches : undefined} />
    </section>
  )
}

function BackToBlog() {
  return <Link to="/blog/" className="back-link"><BackArrow size={18} /> {copy.backToBlog}</Link>
}

function Article({ name }) {
  const { slug } = useParams()
  const { data: post, loading, error } = useApi(`/api/posts/${encodeURIComponent(slug)}/`)
  usePageTitle(`${post?.title || copy.post} | ${name}`)

  return (
    <section className="wrap inner-page article-page">
      <BackToBlog />
      {loading && <p className="status" role="status">{copy.loadingPost}</p>}
      {error === 404 && <p className="status">{copy.postMissing}</p>}
      {error !== null && error !== 404 && <p className="status" role="alert">{copy.postError}</p>}
      {post && (
        <article>
          <header className="article-head">
            <p className="section-label">{post.category.name}</p>
            <h1>{post.title}</h1>
            <p>{post.excerpt}</p>
            <PostMeta post={post} />
          </header>
          <Cover kind={post.cover} label={post.category.cover_label} large />
          <div className="markdown">
            <ReactMarkdown skipHtml remarkPlugins={[remarkGfm]}>{post.body}</ReactMarkdown>
          </div>
        </article>
      )}
    </section>
  )
}

const resumeGroups = [
  { key: 'experience', title: copy.experience, icon: BriefcaseBusiness },
  { key: 'projects', title: copy.projects, icon: Layers3 },
  { key: 'education', title: copy.education, icon: GraduationCap },
]

function Resume({ profile, error, loading }) {
  const name = profile?.name || defaultName
  usePageTitle(`${copy.resume} | ${name}`)
  return (
    <section className="wrap inner-page resume-page">
      <div className="page-head resume-heading">
        <div>
          <p className="section-label"><BriefcaseBusiness size={16} /> {copy.about}</p>
          <h1>{copy.resume}<span>.</span></h1>
        </div>
        <button className="button button-outline" onClick={() => window.print()}>
          <Download size={18} /> {copy.print}
        </button>
      </div>
      {loading && <p className="status" role="status">{copy.loadingResume}</p>}
      {error !== null && <p className="status" role="alert">{copy.resumeError}</p>}
      {profile && (
        <>
          <div className="resume-profile">
            <div>
              <h2>{name}</h2>
              <p className="resume-role">{profile.role}</p>
              <p className="bio">{profile.bio || profile.intro}</p>
              {(profile.location || profile.email || profile.github_url || profile.linkedin_url) && (
                <div className="socials">
                  {profile.location && <span className="profile-location"><MapPin size={18} /> {profile.location}</span>}
                  {profile.email && <a href={`mailto:${profile.email}`}><Mail size={18} /> <span className="screen-email">{copy.email}</span><bdi className="print-email">{profile.email}</bdi></a>}
                  {profile.github_url && <a href={profile.github_url}><GitBranch size={18} /> {copy.github}</a>}
                  {profile.linkedin_url && <a href={profile.linkedin_url}><Link2 size={18} /> {copy.linkedin}</a>}
                </div>
              )}
            </div>
            <Portrait name={name} />
          </div>
          {!!profile.skills.length && (
            <div className="resume-section">
              <h2><CodeXml size={22} /> {copy.skills}</h2>
              <ul className="skills">{profile.skills.map(skill => <li key={skill} dir="auto">{skill}</li>)}</ul>
            </div>
          )}
          {resumeGroups.map(({ key, title, icon: Icon }) => !!profile[key].length && (
            <div className="resume-section" key={key}>
              <h2><Icon size={22} /> {title}</h2>
              <div className={key === 'projects' ? 'timeline timeline-projects' : 'timeline'}>
                {profile[key].map(entry => (
                  <article key={entry.id}>
                    <div className="timeline-head">
                      <h3>{entry.url ? <a href={entry.url}><bdi>{entry.title}</bdi> <ExternalArrow size={16} /></a> : <bdi>{entry.title}</bdi>}</h3>
                      {entry.period && <span>{entry.period}</span>}
                    </div>
                    {entry.organization && <p className="organization"><bdi>{entry.organization}</bdi></p>}
                    {!!entry.description && <p dir="auto">{entry.description}</p>}
                  </article>
                ))}
              </div>
            </div>
          ))}
          {!!profile.languages?.length && (
            <div className="resume-section">
              <h2><Languages size={22} /> {copy.languages}</h2>
              <ul className="skills">{profile.languages.map(language => <li key={language} dir="auto">{language}</li>)}</ul>
            </div>
          )}
        </>
      )}
    </section>
  )
}

function NotFound({ name }) {
  usePageTitle(`${copy.notFound} | ${name}`)
  return (
    <section className="wrap inner-page">
      <div className="page-head">
        <h1>{copy.notFound}<span>.</span></h1>
        <Link className="button button-primary" to="/">{copy.backToHome} <ForwardArrow size={18} /></Link>
      </div>
    </section>
  )
}

export default function App() {
  const profile = useApi('/api/profile/')
  const name = profile.data?.name || defaultName

  return (
    <Layout profile={profile.data}>
      <ScrollToPage />
      <Routes>
        <Route path="/" element={<Home profile={profile.data} />} />
        <Route path="/blog/" element={<Archive name={name} />} />
        <Route path="/blog/:slug/" element={<Article name={name} />} />
        <Route path="/resume/" element={<Resume profile={profile.data} loading={profile.loading} error={profile.error} />} />
        <Route path="*" element={<NotFound name={name} />} />
      </Routes>
    </Layout>
  )
}
