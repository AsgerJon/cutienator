//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DQuick/6.12.0/Qt3DQuick/private/qqmlaspectengine_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DQuick/private/qt3dquick_global_p.h>
#include <Qt3DQuick/Qt3DQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/private/qqmlaspectengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DQuick/private/qqmlaspectengine_p.h>
#include <Qt3DCore/qentity.h>
#include <QtCore/QDebug>
#include <QtQml/QQmlComponent>
#include <QtQml/QQmlContext>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/quick3d/quick3d/qqmlaspectengine.cpp, line 25, as _ZN8Qt3DCore5Quick23QQmlAspectEnginePrivateC1Ev
namespace Qt3DCore::Quick {
inline QQmlAspectEnginePrivate::QQmlAspectEnginePrivate()
    : QObjectPrivate()
    , m_qmlEngine(new QQmlEngine())
    , m_aspectEngine(new QAspectEngine())
    , m_component(nullptr)
{
}
}  // namespace Qt3DCore::Quick

//  from ../qt3d/src/quick3d/quick3d/qqmlaspectengine.cpp, line 135, as _ZN8Qt3DCore5Quick23QQmlAspectEnginePrivate18_q_continueExecuteEv
namespace Qt3DCore::Quick {
inline void QQmlAspectEnginePrivate::_q_continueExecute()
{
    Q_Q(QQmlAspectEngine);

    QObject::disconnect(m_component, SIGNAL(statusChanged(QQmlComponent::Status)),
                        q, SLOT(_q_continueExecute()));

    if (m_component->isError()) {
        const auto errors = m_component->errors();
        for (const QQmlError &error : errors) {
            QMessageLogger(error.url().toString().toLatin1().constData(), error.line(), 0).warning()
                << error;
        }
        emit q->statusChanged(q->status());
        return;
    }

    QObject* obj = m_component->create();

    if (m_component->isError()) {
        const auto errors = m_component->errors();
        for (const QQmlError &error : errors) {
            QMessageLogger(error.url().toString().toLatin1().constData(), error.line(), 0).warning()
                << error;
        }
        emit q->statusChanged(q->status());
        return;
    }

    // Let users know we have loaded the QML file, and the scene has been instantiated.
    // This gives a chance to manipulate the scene before passing it over to the
    // aspect engine. Useful for convenience window classes to set up cameras and surfaces
    // on the framegraph and event sources for the input aspect etc.
    emit q->sceneCreated(obj);
    m_aspectEngine->setRootEntity(QEntityPtr(qobject_cast<QEntity *>(obj)));
    emit q->statusChanged(q->status());
}
}  // namespace Qt3DCore::Quick
//  -----------------------------------------------------------------------

//  Qt3DCore::Quick::QQmlAspectEnginePrivate::QQmlAspectEnginePrivate()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QQmlAspectEnginePrivate *ritual_ZN8Qt3DCore5Quick23QQmlAspectEnginePrivateC1Ev() {
  return new Qt3DCore::Quick::QQmlAspectEnginePrivate();
}

//  QQmlAspectEngine *Qt3DCore::Quick::QQmlAspectEnginePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DCore::Quick::QQmlAspectEngine *ritual_ZN8Qt3DCore5Quick23QQmlAspectEnginePrivate6q_funcEv(
    Qt3DCore::Quick::QQmlAspectEnginePrivate *self) {
  return self->q_func();
}

//  const QQmlAspectEngine
//      *Qt3DCore::Quick::QQmlAspectEnginePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DCore::Quick::QQmlAspectEngine *ritual_ZNK8Qt3DCore5Quick23QQmlAspectEnginePrivate6q_funcEv(
    const Qt3DCore::Quick::QQmlAspectEnginePrivate *self) {
  return self->q_func();
}

//  void Qt3DCore::Quick::QQmlAspectEnginePrivate::_q_continueExecute()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore5Quick23QQmlAspectEnginePrivate18_q_continueExecuteEv(
    Qt3DCore::Quick::QQmlAspectEnginePrivate *self) {
  self->_q_continueExecute();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QQmlComponent *
//      Qt3DCore::Quick::QQmlAspectEnginePrivate::m_component
extern "C" Q_DECL_EXPORT
QQmlComponent *ritual_get_8Qt3DCore5Quick23QQmlAspectEnginePrivate11m_component(
    Qt3DCore::Quick::QQmlAspectEnginePrivate *self) {
  return self->m_component;
}

//  writes the data member QQmlComponent *
//      Qt3DCore::Quick::QQmlAspectEnginePrivate::m_component
extern "C" Q_DECL_EXPORT
void ritual_set_8Qt3DCore5Quick23QQmlAspectEnginePrivate11m_component(
    Qt3DCore::Quick::QQmlAspectEnginePrivate *self,
    QQmlComponent *value) {
  self->m_component = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::Quick::QQmlAspectEnginePrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_Quick_QQmlAspectEnginePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::Quick::QQmlAspectEnginePrivate>());
}
