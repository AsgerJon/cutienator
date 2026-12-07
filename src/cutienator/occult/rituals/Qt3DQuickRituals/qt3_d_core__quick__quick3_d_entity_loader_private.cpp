//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuick/6.12.0/Qt3DQuick/private/quick3dentityloader_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuick/private/qt3dquick_global_p.h>
#include <Qt3DQuick/Qt3DQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/private/quick3dentityloader_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/private/quick3dentityloader_p_p.h>
#include <QtQml/QQmlContext>
#include <QtQml/QQmlEngine>
#include <QtQml/QQmlIncubator>
#include <QtQml/private/qqmlengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 18, as local:quick3dentityloader.cpp:Quick3DQmlOwner
namespace Qt3DCore::Quick {
namespace {
struct Quick3DQmlOwner
{
    Quick3DQmlOwner(QQmlEngine *e, QObject *o)
        : engine(e)
        , object(o)
    {}

    QQmlEngine *engine;
    QObject *object;

    QQmlContext *context() const
    {
        return engine->contextForObject(object);
    }
};
}  // namespace
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 194, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivateC1Ev
namespace Qt3DCore::Quick {
inline Quick3DEntityLoaderPrivate::Quick3DEntityLoaderPrivate()
    : QEntityPrivate(),
      m_incubator(nullptr),
      m_context(nullptr),
      m_component(nullptr),
      m_sourceComponent(nullptr),
      m_entity(nullptr),
      m_status(Quick3DEntityLoader::Null)
{
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 301, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9setStatusENS0_19Quick3DEntityLoader6StatusE
namespace Qt3DCore::Quick {
inline void Quick3DEntityLoaderPrivate::setStatus(Quick3DEntityLoader::Status status)
{
    Q_Q(Quick3DEntityLoader);
    if (status != m_status) {
        m_status = status;
        const bool blocked = q->blockNotifications(true);
        emit q->statusChanged(m_status);
        q->blockNotifications(blocked);
    }
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 34, as local:quick3dentityloader.cpp:_q_findQmlOwner
namespace Qt3DCore::Quick {
namespace {
inline Quick3DQmlOwner _q_findQmlOwner(QObject *object)
{
    auto o = object;
    while (!qmlEngine(o) && o->parent())
        o = o->parent();
    return Quick3DQmlOwner(qmlEngine(o), o);
}
}  // namespace
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 43, as local:quick3dentityloader.cpp:Quick3DEntityLoaderIncubator
namespace Qt3DCore::Quick {
class Quick3DEntityLoaderIncubator : public QQmlIncubator
{
public:
    Quick3DEntityLoaderIncubator(Quick3DEntityLoader *loader)
        : QQmlIncubator(AsynchronousIfNested),
          m_loader(loader)
    {
    }

protected:
    void statusChanged(Status status) final
    {
        Quick3DEntityLoaderPrivate *priv = Quick3DEntityLoaderPrivate::get(m_loader);

        switch (status) {
        case Ready: {
            Q_ASSERT(priv->m_entity == nullptr);
            priv->m_entity = qobject_cast<QEntity *>(object());
            Q_ASSERT(priv->m_entity != nullptr);
            priv->m_entity->setParent(m_loader);
            emit m_loader->entityChanged();
            priv->setStatus(Quick3DEntityLoader::Ready);
            break;
        }

        case Loading: {
            priv->setStatus(Quick3DEntityLoader::Loading);
            break;
        }

        case Error: {
            QQmlEnginePrivate::warning(_q_findQmlOwner(m_loader).engine, errors());
            priv->clear();
            emit m_loader->entityChanged();
            priv->setStatus(Quick3DEntityLoader::Error);
            break;
        }

        default:
            break;
        }
    }

private:
    Quick3DEntityLoader *m_loader;
};
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 205, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate5clearEv
namespace Qt3DCore::Quick {
inline void Quick3DEntityLoaderPrivate::clear()
{
    if (m_incubator) {
        m_incubator->clear();
        delete m_incubator;
        m_incubator = nullptr;
    }

    if (m_entity) {
        m_entity->setParent(Q_NODE_NULLPTR);
        delete m_entity;
        m_entity = nullptr;
    }

    // Only delete m_component if we were loading from a URL otherwise it means
    // m_component = m_sourceComponent which we don't own.
    if (m_component && m_component != m_sourceComponent)
        delete m_component;
    m_component = nullptr;

    if (m_context) {
        delete m_context;
        m_context = nullptr;
    }
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 231, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate14loadFromSourceEv
namespace Qt3DCore::Quick {
inline void Quick3DEntityLoaderPrivate::loadFromSource()
{
    Q_Q(Quick3DEntityLoader);

    if (m_source.isEmpty()) {
        emit q->entityChanged();
        return;
    }

    loadComponent(m_source);
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 243, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate13loadComponentERK4QUrl
namespace Qt3DCore::Quick {
inline void Quick3DEntityLoaderPrivate::loadComponent(const QUrl &source)
{
    Q_Q(Quick3DEntityLoader);

    Q_ASSERT(m_entity == nullptr);
    Q_ASSERT(m_component == nullptr);
    Q_ASSERT(m_context == nullptr);

    auto owner = _q_findQmlOwner(q);
    m_component = new QQmlComponent(owner.engine, owner.object);
    QObject::connect(m_component, SIGNAL(statusChanged(QQmlComponent::Status)),
                     q, SLOT(_q_componentStatusChanged(QQmlComponent::Status)));
    m_component->loadUrl(source, QQmlComponent::Asynchronous);
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 258, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate13loadComponentEP13QQmlComponent
namespace Qt3DCore::Quick {
inline void Quick3DEntityLoaderPrivate::loadComponent(QQmlComponent *component)
{
    Q_ASSERT(m_entity == nullptr);
    Q_ASSERT(m_component == nullptr);
    Q_ASSERT(m_context == nullptr);

    m_component = component;
    _q_componentStatusChanged(m_component ? m_component->status() : QQmlComponent::Null);
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/items/quick3dentityloader.cpp, line 268, as _ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate25_q_componentStatusChangedEN13QQmlComponent6StatusE
namespace Qt3DCore::Quick {
inline void Quick3DEntityLoaderPrivate::_q_componentStatusChanged(QQmlComponent::Status status)
{
    Q_Q(Quick3DEntityLoader);

    Q_ASSERT(m_entity == nullptr);
    Q_ASSERT(m_context == nullptr);
    Q_ASSERT(m_incubator == nullptr);

    if (!m_component) {
        clear();
        emit q->entityChanged();
        return;
    }

    auto owner = _q_findQmlOwner(q);
    if (!m_component->errors().isEmpty()) {
        QQmlEnginePrivate::warning(owner.engine, m_component->errors());
        clear();
        emit q->entityChanged();
        return;
    }

    // Still loading
    if (status != QQmlComponent::Ready)
        return;

    m_context = new QQmlContext(owner.context());
    m_context->setContextObject(owner.object);

    m_incubator = new Quick3DEntityLoaderIncubator(q);
    m_component->create(*m_incubator, m_context);
}
}  // namespace Qt3DCore::Quick
//  -----------------------------------------------------------------------

//  A Qt3DCore::Quick::Quick3DEntityLoaderPrivate that Python can take functions over in. Every Qt3DCore::Quick::Quick3DEntityLoaderPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DCore_Quick_Quick3DEntityLoaderPrivate : public Qt3DCore::Quick::Quick3DEntityLoaderPrivate {
public:
  using Qt3DCore::Quick::Quick3DEntityLoaderPrivate::Quick3DEntityLoaderPrivate;
  void *taken[3] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate8setSceneEPNS_6QSceneE")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8Qt3DCore12QNodePrivate6updateEv")) {
      taken[1] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  void Qt3DCore::QNodePrivate::setScene(QScene *scene)
  void setScene(Qt3DCore::QScene *scene) override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall0 call = reinterpret_cast<CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall1 call = reinterpret_cast<CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::update();
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall2 call = reinterpret_cast<CuteQt3DCore_Quick_Quick3DEntityLoaderPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DCore::Quick::Quick3DEntityLoaderPrivate::Quick3DEntityLoaderPrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::Quick3DEntityLoaderPrivate *ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivateC1Ev() {
  return new CuteQt3DCore_Quick_Quick3DEntityLoaderPrivate();
}

//  Quick3DEntityLoader
//      *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::Quick3DEntityLoader *ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate6q_funcEv(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->q_func();
}

//  const Quick3DEntityLoader
//      *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::Quick::Quick3DEntityLoader *ritual_ZNK8Qt3DCore5Quick26Quick3DEntityLoaderPrivate6q_funcEv(
    const Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->q_func();
}

//  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::setStatus(Quick3DEntity
//      Loader::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9setStatusENS0_19Quick3DEntityLoader6StatusE(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    Qt3DCore::Quick::Quick3DEntityLoader::Status status) {
  self->setStatus(status);
}

//  Quick3DEntityLoaderPrivate
//      *Qt3DCore::Quick::Quick3DEntityLoaderPrivate::get(Quick3DEntityLoader
//      *q)
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::Quick3DEntityLoaderPrivate *ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate3getEPNS0_19Quick3DEntityLoaderE(
    Qt3DCore::Quick::Quick3DEntityLoader *q) {
  return Qt3DCore::Quick::Quick3DEntityLoaderPrivate::get(q);
}

//  a Python function taken by a
//      CuteQt3DCore_Quick_Quick3DEntityLoaderPrivate, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DCore_Quick_Quick3DEntityLoaderPrivate(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DCore_Quick_Quick3DEntityLoaderPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qurl.h>

//  reads the data member QUrl
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_source
extern "C" Q_DECL_EXPORT
QUrl *ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_source(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return &self->m_source;
}

//  writes the data member QUrl
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_source
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_source(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    const QUrl *value) {
  self->m_source = *value;
}

//  reads the data member QQmlContext *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_context
extern "C" Q_DECL_EXPORT
QQmlContext *ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9m_context(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->m_context;
}

//  writes the data member QQmlContext *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_context
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate9m_context(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    QQmlContext *value) {
  self->m_context = value;
}

//  reads the data member QQmlComponent *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_component
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate11m_component(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->m_component;
}

//  writes the data member QQmlComponent *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_component
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate11m_component(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    QQmlComponent *value) {
  self->m_component = value;
}

//  reads the data member QQmlComponent *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_sourceComponent
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate17m_sourceComponent(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->m_sourceComponent;
}

//  writes the data member QQmlComponent *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_sourceComponent
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate17m_sourceComponent(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    QQmlComponent *value) {
  self->m_sourceComponent = value;
}

//  reads the data member QEntity *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_entity
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity *ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_entity(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->m_entity;
}

//  writes the data member QEntity *
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_entity
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_entity(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    Qt3DCore::QEntity *value) {
  self->m_entity = value;
}

//  reads the data member Quick3DEntityLoader::Status
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_status
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::Quick3DEntityLoader::Status ritual_get_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_status(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  return self->m_status;
}

//  writes the data member Quick3DEntityLoader::Status
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::m_status
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick26Quick3DEntityLoaderPrivate8m_status(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    Qt3DCore::Quick::Quick3DEntityLoader::Status value) {
  self->m_status = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate5clearEv(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  self->clear();
}

//  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadFromSource()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate14loadFromSourceEv(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self) {
  self->loadFromSource();
}

//  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadComponent(const
//      QUrl &source)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate13loadComponentERK4QUrl(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    const QUrl *source) {
  self->loadComponent(*source);
}

//  void
//      Qt3DCore::Quick::Quick3DEntityLoaderPrivate::loadComponent(QQmlCompon
//      ent *component)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate13loadComponentEP13QQmlComponent(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    QQmlComponent *component) {
  self->loadComponent(component);
}

//  void Qt3DCore::Quick::Quick3DEntityLoaderPrivate::_q_componentStatusChang
//      ed(QQmlComponent::Status status)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick26Quick3DEntityLoaderPrivate25_q_componentStatusChangedEN13QQmlComponent6StatusE(
    Qt3DCore::Quick::Quick3DEntityLoaderPrivate *self,
    QQmlComponent::Status status) {
  self->_q_componentStatusChanged(status);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::Quick::Quick3DEntityLoaderPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_Quick_Quick3DEntityLoaderPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::Quick::Quick3DEntityLoaderPrivate>());
}
