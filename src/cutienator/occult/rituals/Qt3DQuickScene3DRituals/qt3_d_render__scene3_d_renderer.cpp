//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h, Qt
//  6.12.0.
//  Edited by hand on 2026-11-26: moc's output for
//  'Qt3DRender::Scene3DRenderer' is pasted in, cut from what the moc of Qt
//  6.12.0 writes for its header: Qt's library keeps it to itself; added are
//  2 rituals that lean on what moc writes for a class of the part Qt keeps
//  to itself, whose ritual file carries moc's output, drafted by a copy of
//  the generator that lets those names through. A copy of a meta-object is a
//  second one: 'qobject_cast' between it and Qt's own does not match. Kept
//  as it is when the generator runs again.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <Qt3DQuickScene3D/Qt3DQuickScene3D>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuickScene3D/6.12.0/Qt3DQuickScene3D/private/scene3drenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#include <QtCore/qmetaobject.h>
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmetatype.h>
#include <QtCore/qtmochelpers.h>
#include <memory>
#include <QtCore/qxptype_traits.h>
#include <Qt3DQuickScene3D/private/scene3drenderer_p.h>
#include <Qt3DCore/qaspectengine.h>
#include <Qt3DRender/qrenderaspect.h>
#include <QtCore/qthread.h>
#include <QtGui/qopenglcontext.h>
#include <qopenglframebufferobject.h>
#include <QtQuick/qquickwindow.h>
#include <QtGui/rhi/qrhi.h>
#include <Qt3DRender/private/qrenderaspect_p.h>
#include <Qt3DRender/private/abstractrenderer_p.h>
#include <Qt3DCore/private/qaspectengine_p.h>
#include <Qt3DCore/private/qaspectmanager_p.h>
#include <Qt3DCore/private/qchangearbiter_p.h>
#include <Qt3DCore/private/qservicelocator_p.h>
#include <Qt3DQuickScene3D/private/scene3ditem_p.h>
#include <Qt3DQuickScene3D/private/scene3dlogging_p.h>
#include <Qt3DQuickScene3D/private/scene3dsgnode_p.h>
#include <QtQuick/private/qquickwindow_p.h>
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    NOASSERTION
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from Qt3DQuickScene3D__Qt3DRender_Scene3DRenderer.cpp, line 1, as moc:Qt3DRender::Scene3DRenderer
#ifndef Q_CONSTINIT
#define Q_CONSTINIT
#endif
QT_WARNING_PUSH
QT_WARNING_DISABLE_DEPRECATED
namespace {
struct qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t {};
} // unnamed namespace

template <> constexpr inline auto Qt3DRender::Scene3DRenderer::qt_create_metaobjectdata<qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t>()
{
    namespace QMC = QtMocConstants;
    QtMocHelpers::StringRefStorage qt_stringData {
        "Qt3DRender::Scene3DRenderer",
        "shutdown",
        ""
    };

    QtMocHelpers::UintData qt_methods {
        // Slot 'shutdown'
        QtMocHelpers::SlotData<void()>(1, 2, QMC::AccessPublic, QMetaType::Void),
    };
    QtMocHelpers::UintData qt_properties {
    };
    QtMocHelpers::UintData qt_enums {
    };
    return QtMocHelpers::metaObjectData<Scene3DRenderer, qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t>(QMC::MetaObjectFlag{}, qt_stringData,
            qt_methods, qt_properties, qt_enums);
}
Q_CONSTINIT const QMetaObject Qt3DRender::Scene3DRenderer::staticMetaObject = { {
    QMetaObject::SuperData::link<QObject::staticMetaObject>(),
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t>.stringdata,
    qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t>.data,
    qt_static_metacall,
    nullptr,
    qt_staticMetaObjectRelocatingContent<qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t>.metaTypes,
    nullptr
} };

void Qt3DRender::Scene3DRenderer::qt_static_metacall(QObject *_o, QMetaObject::Call _c, int _id, void **_a)
{
    auto *_t = static_cast<Scene3DRenderer *>(_o);
    if (_c == QMetaObject::InvokeMetaMethod) {
        switch (_id) {
        case 0: _t->shutdown(); break;
        default: ;
        }
    }
    (void)_a;
}

const QMetaObject *Qt3DRender::Scene3DRenderer::metaObject() const
{
    return QObject::d_ptr->metaObject ? QObject::d_ptr->dynamicMetaObject() : &staticMetaObject;
}

void *Qt3DRender::Scene3DRenderer::qt_metacast(const char *_clname)
{
    if (!_clname) return nullptr;
    if (!strcmp(_clname, qt_staticMetaObjectStaticContent<qt_meta_tag_ZN10Qt3DRender15Scene3DRendererE_t>.strings))
        return static_cast<void*>(this);
    return QObject::qt_metacast(_clname);
}

int Qt3DRender::Scene3DRenderer::qt_metacall(QMetaObject::Call _c, int _id, void **_a)
{
    _id = QObject::qt_metacall(_c, _id, _a);
    if (_id < 0)
        return _id;
    if (_c == QMetaObject::InvokeMetaMethod) {
        if (_id < 1)
            qt_static_metacall(this, _c, _id, _a);
        _id -= 1;
    }
    if (_c == QMetaObject::RegisterMethodArgumentMetaType) {
        if (_id < 1)
            *reinterpret_cast<QMetaType *>(_a[0]) = QMetaType();
        _id -= 1;
    }
    return _id;
}
QT_WARNING_POP

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 171, as _ZN10Qt3DRender15Scene3DRenderer8shutdownEv
namespace Qt3DRender {
inline void Scene3DRenderer::shutdown()
{
    if (!m_needsShutdown)
        return;
    m_needsShutdown = false;

    m_quickRenderer->shutdown(this);
    delete m_quickRenderer;
    m_quickRenderer = nullptr;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3dlogging.cpp, line 10, as _ZN10Qt3DRender7Scene3DEv
namespace Qt3DRender {
inline const QLoggingCategory &Scene3D()
{
    static const QLoggingCategory category("Qt3D.Scene3D", QtWarningMsg);
    return category;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 594, as _ZN10Qt3DRender15Scene3DRenderer13QuickRendererC2Ev
namespace Qt3DRender {
inline Scene3DRenderer::QuickRenderer::QuickRenderer() {}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 101, as _ZN10Qt3DRender15Scene3DRendererC1Ev
namespace Qt3DRender {
inline Scene3DRenderer::Scene3DRenderer()
    : QObject()
    , m_aspectEngine(nullptr)
    , m_renderAspect(nullptr)
    , m_node(nullptr)
    , m_window(nullptr)
    , m_needsShutdown(true)
    , m_shouldRender(false)
    , m_dirtyViews(false)
    , m_skipFrame(false)
    , m_allowRendering(0)
    , m_compositingMode(Scene3DItem::FBO)
{

}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 154, as _ZN10Qt3DRender15Scene3DRendererD1Ev
namespace Qt3DRender {
inline Scene3DRenderer::~Scene3DRenderer()
{
    qCDebug(Scene3D) << Q_FUNC_INFO << QThread::currentThread();
    shutdown();
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 160, as _ZNK10Qt3DRender15Scene3DRenderer6sgNodeEv
namespace Qt3DRender {
inline Scene3DSGNode *Scene3DRenderer::sgNode() const
{
    return m_node;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 188, as _ZN10Qt3DRender15Scene3DRenderer11allowRenderEv
namespace Qt3DRender {
inline void Scene3DRenderer::allowRender()
{
    m_allowRendering.release(1);
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 193, as _ZN10Qt3DRender15Scene3DRenderer18setCompositingModeENS_11Scene3DItem15CompositingModeE
namespace Qt3DRender {
inline void Scene3DRenderer::setCompositingMode(Scene3DItem::CompositingMode mode)
{
    m_compositingMode = mode;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 198, as _ZN10Qt3DRender15Scene3DRenderer12setSkipFrameEb
namespace Qt3DRender {
inline void Scene3DRenderer::setSkipFrame(bool skip)
{
    m_skipFrame = skip;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 203, as _ZN10Qt3DRender15Scene3DRenderer14setMultisampleEb
namespace Qt3DRender {
inline void Scene3DRenderer::setMultisample(bool multisample)
{
    m_multisample = multisample;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 208, as _ZN10Qt3DRender15Scene3DRenderer15setBoundingSizeERK5QSize
namespace Qt3DRender {
inline void Scene3DRenderer::setBoundingSize(const QSize &size)
{
    m_boundingRectSize = size;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 165, as _ZNK10Qt3DRender15Scene3DRenderer5isYUpEv
namespace Qt3DRender {
inline bool Scene3DRenderer::isYUp() const
{
    return m_quickRenderer ? m_quickRenderer->isYUp() : true;
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 183, as _ZN10Qt3DRender15Scene3DRenderer17beforeSynchronizeEv
namespace Qt3DRender {
inline void Scene3DRenderer::beforeSynchronize()
{
    m_quickRenderer->beforeSynchronize(this);
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 136, as _ZN10Qt3DRender15Scene3DRenderer9setWindowEP12QQuickWindow
namespace Qt3DRender {
inline void Scene3DRenderer::setWindow(QQuickWindow *window)
{
    if (window == m_window)
        return;

    QObject::disconnect(m_window);
    m_window = window;

    if (m_window) {
        QObject::connect(m_window, &QQuickWindow::beforeRendering, this,
                         [this] () { m_quickRenderer->beforeRendering(this); }, Qt::DirectConnection);
        QObject::connect(m_window, &QQuickWindow::beforeRenderPassRecording, this,
                         [this] () { m_quickRenderer->beforeRenderPassRecording(this); }, Qt::DirectConnection);
    } else {
        shutdown();
    }
}
}  // namespace Qt3DRender

//  from ../qt3d/src/quick3d/quick3dscene3d/scene3drenderer.cpp, line 31, as local:scene3drenderer.cpp:ContextSaver
namespace Qt3DRender {
class ContextSaver
{
public:
    explicit ContextSaver(QOpenGLContext *context = QOpenGLContext::currentContext())
        : m_context(context),
          m_surface(context ? context->surface() : nullptr)
    {
    }

    ~ContextSaver()
    {
        if (m_context && m_context->surface() != m_surface)
            m_context->makeCurrent(m_surface);
    }

    QOpenGLContext *context() const { return m_context; }
    QSurface *surface() const { return m_surface; }

private:
    QOpenGLContext * const m_context;
    QSurface * const m_surface;
};
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::Scene3DRenderer that Python can take functions over in. Every Qt3DRender::Scene3DRenderer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Scene3DRendererCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQt3DRender_Scene3DRendererCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Scene3DRendererCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Scene3DRendererCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Scene3DRendererCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Scene3DRendererCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQt3DRender_Scene3DRendererCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQt3DRender_Scene3DRenderer : public Qt3DRender::Scene3DRenderer {
public:
  using Qt3DRender::Scene3DRenderer::Scene3DRenderer;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall0 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall1 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall2 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall3 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall4 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall5 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQt3DRender_Scene3DRendererCall6 call = reinterpret_cast<CuteQt3DRender_Scene3DRendererCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : Qt3DRender::Scene3DRenderer::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return Qt3DRender::Scene3DRenderer::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *Qt3DRender::Scene3DRenderer::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10Qt3DRender15Scene3DRenderer10metaObjectEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return self->metaObject();
}

//  void *Qt3DRender::Scene3DRenderer::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10Qt3DRender15Scene3DRenderer11qt_metacastEPKc(
    Qt3DRender::Scene3DRenderer *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DRender::Scene3DRenderer::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10Qt3DRender15Scene3DRenderer11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DRender::Scene3DRenderer *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DRender::Scene3DRenderer::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10Qt3DRender15Scene3DRenderer2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DRender::Scene3DRenderer::tr(s, c, n));
}

//  Qt3DRender::Scene3DRenderer::Scene3DRenderer()
extern "C" Q_DECL_EXPORT
Qt3DRender::Scene3DRenderer *ritual_ZN10Qt3DRender15Scene3DRendererC1Ev() {
  return new CuteQt3DRender_Scene3DRenderer();
}

//  Qt3DRender::Scene3DRenderer::~Scene3DRenderer()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRendererD1Ev(
    Qt3DRender::Scene3DRenderer *self) {
  delete self;
}

//  Scene3DSGNode *Qt3DRender::Scene3DRenderer::sgNode() const
extern "C" Q_DECL_EXPORT
Qt3DRender::Scene3DSGNode *ritual_ZNK10Qt3DRender15Scene3DRenderer6sgNodeEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return self->sgNode();
}

//  void Qt3DRender::Scene3DRenderer::allowRender()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer11allowRenderEv(
    Qt3DRender::Scene3DRenderer *self) {
  self->allowRender();
}

//  void Qt3DRender::Scene3DRenderer::setCompositingMode(Scene3DItem::Composi
//      tingMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer18setCompositingModeENS_11Scene3DItem15CompositingModeE(
    Qt3DRender::Scene3DRenderer *self,
    Qt3DRender::Scene3DItem::CompositingMode mode) {
  self->setCompositingMode(mode);
}

//  void Qt3DRender::Scene3DRenderer::setSkipFrame(bool skip)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer12setSkipFrameEb(
    Qt3DRender::Scene3DRenderer *self,
    bool skip) {
  self->setSkipFrame(skip);
}

//  void Qt3DRender::Scene3DRenderer::setMultisample(bool multisample)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer14setMultisampleEb(
    Qt3DRender::Scene3DRenderer *self,
    bool multisample) {
  self->setMultisample(multisample);
}

//  void Qt3DRender::Scene3DRenderer::setBoundingSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer15setBoundingSizeERK5QSize(
    Qt3DRender::Scene3DRenderer *self,
    const QSize *size) {
  self->setBoundingSize(*size);
}

//  bool Qt3DRender::Scene3DRenderer::multisample() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender15Scene3DRenderer11multisampleEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return self->multisample();
}

//  QSize Qt3DRender::Scene3DRenderer::boundingSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10Qt3DRender15Scene3DRenderer12boundingSizeEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return new QSize(self->boundingSize());
}

//  bool Qt3DRender::Scene3DRenderer::isYUp() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender15Scene3DRenderer5isYUpEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return self->isYUp();
}

//  void Qt3DRender::Scene3DRenderer::beforeSynchronize()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer17beforeSynchronizeEv(
    Qt3DRender::Scene3DRenderer *self) {
  self->beforeSynchronize();
}

//  void Qt3DRender::Scene3DRenderer::setWindow(QQuickWindow *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer9setWindowEP12QQuickWindow(
    Qt3DRender::Scene3DRenderer *self,
    QQuickWindow *window) {
  self->setWindow(window);
}

//  bool Qt3DRender::Scene3DRenderer::hasShutdown() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender15Scene3DRenderer11hasShutdownEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return self->hasShutdown();
}

//  QRenderAspect *Qt3DRender::Scene3DRenderer::renderAspect() const
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_ZNK10Qt3DRender15Scene3DRenderer12renderAspectEv(
    const Qt3DRender::Scene3DRenderer *self) {
  return self->renderAspect();
}

//  void Qt3DRender::Scene3DRenderer::shutdown()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender15Scene3DRenderer8shutdownEv(
    Qt3DRender::Scene3DRenderer *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "Qt3DRender::Scene3DRenderer")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "shutdown()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "shutdown()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  a Python function taken by a CuteQt3DRender_Scene3DRenderer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_Scene3DRenderer(
    Qt3DRender::Scene3DRenderer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_Scene3DRenderer *>(self)->take(key, call);
}

//  the method list moc wrote for Qt3DRender::Scene3DRenderer, for the extra
//      method lists of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_Qt3DRender_Scene3DRenderer() {
  return &Qt3DRender::Scene3DRenderer::staticMetaObject;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Qt3DCore::QAspectEngine *
//      Qt3DRender::Scene3DRenderer::m_aspectEngine
extern "C" Q_DECL_EXPORT
Qt3DCore::QAspectEngine *ritual_get_10Qt3DRender15Scene3DRenderer14m_aspectEngine(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_aspectEngine;
}

//  writes the data member Qt3DCore::QAspectEngine *
//      Qt3DRender::Scene3DRenderer::m_aspectEngine
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer14m_aspectEngine(
    Qt3DRender::Scene3DRenderer *self,
    Qt3DCore::QAspectEngine *value) {
  self->m_aspectEngine = value;
}

//  reads the data member QRenderAspect *
//      Qt3DRender::Scene3DRenderer::m_renderAspect
extern "C" Q_DECL_EXPORT
Qt3DRender::QRenderAspect *ritual_get_10Qt3DRender15Scene3DRenderer14m_renderAspect(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_renderAspect;
}

//  writes the data member QRenderAspect *
//      Qt3DRender::Scene3DRenderer::m_renderAspect
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer14m_renderAspect(
    Qt3DRender::Scene3DRenderer *self,
    Qt3DRender::QRenderAspect *value) {
  self->m_renderAspect = value;
}

//  reads the data member Scene3DSGNode * Qt3DRender::Scene3DRenderer::m_node
extern "C" Q_DECL_EXPORT
Qt3DRender::Scene3DSGNode *ritual_get_10Qt3DRender15Scene3DRenderer6m_node(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_node;
}

//  writes the data member Scene3DSGNode *
//      Qt3DRender::Scene3DRenderer::m_node
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer6m_node(
    Qt3DRender::Scene3DRenderer *self,
    Qt3DRender::Scene3DSGNode *value) {
  self->m_node = value;
}

//  reads the data member QQuickWindow *
//      Qt3DRender::Scene3DRenderer::m_window
extern "C" Q_DECL_EXPORT
QQuickWindow *ritual_get_10Qt3DRender15Scene3DRenderer8m_window(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_window;
}

//  writes the data member QQuickWindow *
//      Qt3DRender::Scene3DRenderer::m_window
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer8m_window(
    Qt3DRender::Scene3DRenderer *self,
    QQuickWindow *value) {
  self->m_window = value;
}

//  reads the data member QSize Qt3DRender::Scene3DRenderer::m_lastSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender15Scene3DRenderer10m_lastSize(
    Qt3DRender::Scene3DRenderer *self) {
  return &self->m_lastSize;
}

//  writes the data member QSize Qt3DRender::Scene3DRenderer::m_lastSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer10m_lastSize(
    Qt3DRender::Scene3DRenderer *self,
    const QSize *value) {
  self->m_lastSize = *value;
}

//  reads the data member QSize
//      Qt3DRender::Scene3DRenderer::m_boundingRectSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_10Qt3DRender15Scene3DRenderer18m_boundingRectSize(
    Qt3DRender::Scene3DRenderer *self) {
  return &self->m_boundingRectSize;
}

//  writes the data member QSize
//      Qt3DRender::Scene3DRenderer::m_boundingRectSize
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer18m_boundingRectSize(
    Qt3DRender::Scene3DRenderer *self,
    const QSize *value) {
  self->m_boundingRectSize = *value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_multisample
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer13m_multisample(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_multisample;
}

//  writes the data member bool Qt3DRender::Scene3DRenderer::m_multisample
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer13m_multisample(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_multisample = value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_lastMultisample
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer17m_lastMultisample(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_lastMultisample;
}

//  writes the data member bool
//      Qt3DRender::Scene3DRenderer::m_lastMultisample
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer17m_lastMultisample(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_lastMultisample = value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_needsShutdown
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer15m_needsShutdown(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_needsShutdown;
}

//  writes the data member bool Qt3DRender::Scene3DRenderer::m_needsShutdown
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer15m_needsShutdown(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_needsShutdown = value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_shouldRender
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer14m_shouldRender(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_shouldRender;
}

//  writes the data member bool Qt3DRender::Scene3DRenderer::m_shouldRender
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer14m_shouldRender(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_shouldRender = value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_dirtyViews
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer12m_dirtyViews(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_dirtyViews;
}

//  writes the data member bool Qt3DRender::Scene3DRenderer::m_dirtyViews
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer12m_dirtyViews(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_dirtyViews = value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_skipFrame
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer11m_skipFrame(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_skipFrame;
}

//  writes the data member bool Qt3DRender::Scene3DRenderer::m_skipFrame
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer11m_skipFrame(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_skipFrame = value;
}

//  reads the data member Scene3DItem::CompositingMode
//      Qt3DRender::Scene3DRenderer::m_compositingMode
extern "C" Q_DECL_EXPORT
Qt3DRender::Scene3DItem::CompositingMode ritual_get_10Qt3DRender15Scene3DRenderer17m_compositingMode(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_compositingMode;
}

//  writes the data member Scene3DItem::CompositingMode
//      Qt3DRender::Scene3DRenderer::m_compositingMode
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer17m_compositingMode(
    Qt3DRender::Scene3DRenderer *self,
    Qt3DRender::Scene3DItem::CompositingMode value) {
  self->m_compositingMode = value;
}

//  reads the data member bool Qt3DRender::Scene3DRenderer::m_resetRequested
extern "C" Q_DECL_EXPORT
bool ritual_get_10Qt3DRender15Scene3DRenderer16m_resetRequested(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_resetRequested;
}

//  writes the data member bool Qt3DRender::Scene3DRenderer::m_resetRequested
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer16m_resetRequested(
    Qt3DRender::Scene3DRenderer *self,
    bool value) {
  self->m_resetRequested = value;
}

//  reads the data member QuickRenderer *
//      Qt3DRender::Scene3DRenderer::m_quickRenderer
extern "C" Q_DECL_EXPORT
Qt3DRender::Scene3DRenderer::QuickRenderer *ritual_get_10Qt3DRender15Scene3DRenderer15m_quickRenderer(
    Qt3DRender::Scene3DRenderer *self) {
  return self->m_quickRenderer;
}

//  writes the data member QuickRenderer *
//      Qt3DRender::Scene3DRenderer::m_quickRenderer
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender15Scene3DRenderer15m_quickRenderer(
    Qt3DRender::Scene3DRenderer *self,
    Qt3DRender::Scene3DRenderer::QuickRenderer *value) {
  self->m_quickRenderer = value;
}
