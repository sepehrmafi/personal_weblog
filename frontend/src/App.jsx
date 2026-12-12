import { useEffect } from 'react'
import {
  ArrowDown, ArrowLeft, ArrowRight, ArrowUpLeft, Atom, BookOpen, BriefcaseBusiness,
  CalendarDays, CodeXml, Download, GitBranch, GraduationCap, Languages, Layers3, Link2,
  Mail, MapPin, Search, Sparkle, Terminal, Timer,
} from 'lucide-react'
import {
  Link, NavLink, Route, Routes, useLocation, useParams, useSearchParams,
} from 'react-router-dom'
import ReactMarkdown from 'react-markdown'
import remarkGfm from 'remark-gfm'
import { formatDate, formatNumber, useApi } from './api'

const portrait = `${import.meta.env.BASE_URL}images/sepehr.webp`
const defaultName = 'سپهر مافی بردبار'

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
    <Link className="brand" to="/" aria-label={`${name}، صفحهٔ اصلی`}>
      <span className="brand-mark"><CodeXml size={21} aria-hidden="true" /></span>
      <span>{name}</span>
    </Link>
  )
}

function Layout({ profile, children }) {
  const { pathname, search } = useLocation()
  const base = import.meta.env.MODE === 'pages' ? new URL(document.baseURI).pathname : '/'
  const skipHref = `${base.replace(/\/$/, '')}${pathname}${search}#main`
  const name = profile?.name || defaultName
  return (
    <>
      <a className="skip-link" href={skipHref}>پرش به محتوا</a>
      <header className="site-header">
        <div className="wrap header-inner">
          <Brand name={name} />
          <nav className="site-nav" aria-label="منوی اصلی">
            <NavLink to="/" end>خانه</NavLink>
            <NavLink to="/blog/">وبلاگ</NavLink>
            <NavLink to="/resume/">رزومه</NavLink>
          </nav>
          <Link className="button button-outline header-action" to="/resume/">
            مشاهدهٔ رزومه <ArrowUpLeft size={16} />
          </Link>
        </div>
      </header>
      <main id="main" tabIndex={-1}>{children}</main>
      <footer className="site-footer">
        <div className="wrap footer-inner">
          <Brand name={name} />
          <nav aria-label="پیوندهای پایین صفحه">
            <Link to="/blog/">وبلاگ</Link>
            <Link to="/resume/">رزومه</Link>
          </nav>
          <span className="copyright">© {new Intl.DateTimeFormat('fa-IR', { year: 'numeric' }).format(new Date())}</span>
        </div>
      </footer>
    </>
  )
}

function Portrait({ name }) {
  return (
    <div className="portrait-stage">
      <div className="portrait-grid" aria-hidden="true" />
      <div className="orbit orbit-outer" aria-hidden="true" />
      <div className="orbit orbit-inner" aria-hidden="true" />
      <span className="orbit-dot orbit-dot-first" aria-hidden="true" />
      <span className="orbit-dot orbit-dot-second" aria-hidden="true" />
      <Sparkle className="portrait-star" size={24} strokeWidth={1.25} aria-hidden="true" />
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
      <span className="cover-corner" />
      <span className="cover-pixels"><i /><i /><i /></span>
    </div>
  )
}

function PostMeta({ post }) {
  return (
    <div className="post-meta">
      <span><CalendarDays size={14} /><time dateTime={post.published_at}>{formatDate(post.published_at)}</time></span>
      <span><Timer size={15} /> {formatNumber(post.reading_minutes)} دقیقه مطالعه</span>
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
            <span className="post-arrow"><ArrowUpLeft size={18} /></span>
          </div>
        </div>
      </Link>
    </article>
  )
}

function PostList({ posts, loading, error, empty = 'هنوز نوشته‌ای منتشر نشده است.' }) {
  if (loading) return <p className="status" role="status">در حال دریافت نوشته‌ها…</p>
  if (error !== null) return <p className="status" role="alert">دریافت نوشته‌ها ممکن نشد. صفحه را دوباره بارگذاری کنید.</p>
  if (!posts?.length) return <p className="status">{empty}</p>
  return <div className="posts-grid">{posts.map(post => <PostCard key={post.slug} post={post} />)}</div>
}

function Home({ profile }) {
  const { data, loading, error } = useApi('/api/posts/?limit=3')
  const name = profile?.name || defaultName
  const featuredSkills = profile?.skills.slice(0, 5) || []
  const featuredProjects = profile?.projects.slice(0, 3) || []
  usePageTitle(`${name} | وبلاگ و رزومه`)
  return (
    <>
      <section className="hero">
        <div className="wrap hero-inner">
          <div className="hero-copy">
            <p className="role"><span />{profile?.role || 'توسعه‌دهندهٔ نرم‌افزار'}</p>
            <h1>{name}<span>.</span></h1>
            <p className="hero-intro">
              {profile?.intro || 'اینجا دربارهٔ مهندسی نرم‌افزار، توسعهٔ وب و درس‌هایی که از ساختن می‌گیرم می‌نویسم.'}
            </p>
            <div className="hero-actions">
              <Link className="button button-primary" to="/blog/"><BookOpen size={18} /> خواندن وبلاگ <ArrowLeft size={18} /></Link>
              <Link className="button button-outline" to="/resume/">دربارهٔ من <ArrowUpLeft size={17} /></Link>
            </div>
            {!!featuredSkills.length && (
              <ul className="hero-skills" aria-label="فناوری‌های اصلی">
                {featuredSkills.map(skill => <li key={skill} dir="auto">{skill}</li>)}
              </ul>
            )}
            <a className="scroll-link" href="#latest"><ArrowDown size={16} /> تازه‌ترین نوشته‌ها</a>
          </div>
          <Portrait name={name} />
        </div>
      </section>

      <section className="latest" id="latest">
        <div className="wrap">
          <div className="section-head">
            <div>
              <p className="section-label"><BookOpen size={15} /> وبلاگ</p>
              <h2>تازه‌ترین نوشته‌ها<span>.</span></h2>
            </div>
            <Link className="button button-outline" to="/blog/">همهٔ نوشته‌ها <ArrowLeft size={17} /></Link>
          </div>
          <PostList posts={data?.posts} loading={loading} error={error} />
        </div>
      </section>

      {!!featuredProjects.length && (
        <section className="featured-projects">
          <div className="wrap">
            <div className="section-head">
              <h2>پروژه‌های منتخب<span>.</span></h2>
              <Link className="button button-outline" to="/resume/">مشاهدهٔ رزومه <ArrowLeft size={17} /></Link>
            </div>
            <div className="projects-grid">
              {featuredProjects.map(project => (
                <article className="project-card" key={project.id}>
                  <Layers3 size={21} aria-hidden="true" />
                  <h3><bdi>{project.title}</bdi></h3>
                  {project.description && <p>{project.description}</p>}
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

  usePageTitle(`وبلاگ | ${name}`)

  function changeFilter(key, value) {
    const next = new URLSearchParams(params)
    if (value) next.set(key, value)
    else next.delete(key)
    setParams(next, { replace: key === 'q' })
  }

  return (
    <section className="wrap inner-page archive">
      <div className="page-head">
        <p className="section-label"><BookOpen size={16} /> یادداشت‌های فنی</p>
        <h1>وبلاگ<span>.</span></h1>
        <p>یادداشت‌هایی دربارهٔ توسعهٔ بک‌اند، طراحی API، پایگاه داده و اجرای سرویس‌ها.</p>
      </div>
      <div className="archive-tools">
        <div className="filter-list" aria-label="دسته‌بندی‌ها">
          <button className="filter" aria-pressed={!category} onClick={() => changeFilter('category', '')}>همه</button>
          {categories?.map(item => (
            <button className="filter" key={item.slug} aria-pressed={category === item.slug}
              onClick={() => changeFilter('category', item.slug)}>{item.name}</button>
          ))}
        </div>
        <label className="search">
          <Search size={18} aria-hidden="true" />
          <input aria-label="جست‌وجوی نوشته‌ها" type="search" value={query} maxLength={120}
            placeholder="جست‌وجوی نوشته‌ها" onChange={event => changeFilter('q', event.target.value)} />
        </label>
      </div>
      <PostList posts={data?.posts} loading={loading} error={error}
        empty={query || category ? 'نوشته‌ای با این فیلتر پیدا نشد.' : undefined} />
    </section>
  )
}

function BackToBlog() {
  return <Link to="/blog/" className="back-link"><ArrowRight size={18} /> بازگشت به وبلاگ</Link>
}

function Article({ name }) {
  const { slug } = useParams()
  const { data: post, loading, error } = useApi(`/api/posts/${encodeURIComponent(slug)}/`)
  usePageTitle(`${post?.title || 'نوشته'} | ${name}`)

  return (
    <section className="wrap inner-page article-page">
      <BackToBlog />
      {loading && <p className="status" role="status">در حال دریافت نوشته…</p>}
      {error === 404 && <p className="status">این نوشته پیدا نشد.</p>}
      {error !== null && error !== 404 && <p className="status" role="alert">دریافت نوشته ممکن نشد. صفحه را دوباره بارگذاری کنید.</p>}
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
  { key: 'experience', title: 'سوابق کاری', icon: BriefcaseBusiness },
  { key: 'projects', title: 'مشارکت در پروژه‌ها', icon: Layers3 },
  { key: 'education', title: 'تحصیلات', icon: GraduationCap },
]

function Resume({ profile, error, loading }) {
  const name = profile?.name || defaultName
  usePageTitle(`رزومه | ${name}`)
  return (
    <section className="wrap inner-page resume-page">
      <div className="page-head resume-heading">
        <div>
          <p className="section-label"><BriefcaseBusiness size={16} /> دربارهٔ من</p>
          <h1>رزومه<span>.</span></h1>
        </div>
        <button className="button button-outline" onClick={() => window.print()}>
          <Download size={18} /> چاپ / ذخیرهٔ PDF
        </button>
      </div>
      {loading && <p className="status" role="status">در حال دریافت رزومه…</p>}
      {error !== null && <p className="status" role="alert">دریافت رزومه ممکن نشد. صفحه را دوباره بارگذاری کنید.</p>}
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
                  {profile.email && <a href={`mailto:${profile.email}`}><Mail size={18} /> <span className="screen-email">ایمیل</span><bdi className="print-email">{profile.email}</bdi></a>}
                  {profile.github_url && <a href={profile.github_url}><GitBranch size={18} /> گیت‌هاب</a>}
                  {profile.linkedin_url && <a href={profile.linkedin_url}><Link2 size={18} /> لینکدین</a>}
                </div>
              )}
            </div>
            <Portrait name={name} />
          </div>
          {!!profile.skills.length && (
            <div className="resume-section">
              <h2><CodeXml size={22} /> مهارت‌های فنی</h2>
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
                      <h3>{entry.url ? <a href={entry.url}><bdi>{entry.title}</bdi> <ArrowUpLeft size={16} /></a> : <bdi>{entry.title}</bdi>}</h3>
                      {entry.period && <span>{entry.period}</span>}
                    </div>
                    {entry.organization && <p className="organization"><bdi>{entry.organization}</bdi></p>}
                    {!!entry.description && <p>{entry.description}</p>}
                  </article>
                ))}
              </div>
            </div>
          ))}
          {!!profile.languages?.length && (
            <div className="resume-section">
              <h2><Languages size={22} /> زبان‌ها</h2>
              <ul className="skills">{profile.languages.map(language => <li key={language} dir="auto">{language}</li>)}</ul>
            </div>
          )}
        </>
      )}
    </section>
  )
}

function NotFound({ name }) {
  usePageTitle(`صفحه پیدا نشد | ${name}`)
  return (
    <section className="wrap inner-page">
      <div className="page-head">
        <h1>صفحه پیدا نشد<span>.</span></h1>
        <Link className="button button-primary" to="/">بازگشت به خانه <ArrowLeft size={18} /></Link>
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
