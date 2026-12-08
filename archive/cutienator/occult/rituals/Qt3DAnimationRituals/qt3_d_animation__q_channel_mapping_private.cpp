//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qchannelmapping_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qchannelmapping_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qabstractchannelmapping.h>
#include <Qt3DAnimation/private/qabstractchannelmapping_p.h>
#include <Qt3DAnimation/qchannelmapping.h>
#include <Qt3DAnimation/private/qchannelmapping_p.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/QMetaProperty>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qchannelmapping.cpp, line 16, as local:qchannelmapping.cpp:componentCountForValue
namespace Qt3DAnimation {
namespace {
inline template<typename T>
int componentCountForValue(const T &)
{
    return 0;
}
}  // namespace
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qabstractchannelmapping.cpp, line 11, as _ZN13Qt3DAnimation30QAbstractChannelMappingPrivateC2Ev
namespace Qt3DAnimation {
inline QAbstractChannelMappingPrivate::QAbstractChannelMappingPrivate()
    : Qt3DCore::QNodePrivate()
    , m_mappingType(ChannelMapping)
{
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qchannelmapping.cpp, line 69, as _ZN13Qt3DAnimation22QChannelMappingPrivateC1Ev
namespace Qt3DAnimation {
inline QChannelMappingPrivate::QChannelMappingPrivate()
    : QAbstractChannelMappingPrivate()
    , m_channelName()
    , m_target(nullptr)
    , m_property()
    , m_propertyName(nullptr)
    , m_type(static_cast<int>(QMetaType::UnknownType))
    , m_componentCount(0)
{
    m_mappingType = ChannelMapping;
}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qchannelmapping.cpp, line 35, as local:qchannelmapping.cpp:componentCountForType
namespace Qt3DAnimation {
namespace {
inline int componentCountForType(int type, const QVariant &value)
{
    const int vectorOfFloatTypeId = qMetaTypeId<QList<float>>();

    if (type == vectorOfFloatTypeId)
        return componentCountForValue<QList<float>>(value.value<QList<float>>());

    switch (type) {
    case QMetaType::Float:
    case QMetaType::Double:
        return 1;

    case QMetaType::QVector2D:
        return 2;

    case QMetaType::QVector3D:
    case QMetaType::QColor:
        return 3;

    case QMetaType::QVector4D:
    case QMetaType::QQuaternion:
        return 4;

    case QMetaType::QVariantList:
        return componentCountForValue<QVariantList>(value.toList());

    default:
        qWarning() << "Unhandled animation type";
        return 0;
    }
}
}  // namespace
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qchannelmapping.cpp, line 86, as _ZN13Qt3DAnimation22QChannelMappingPrivate39updatePropertyNameTypeAndComponentCountEv
namespace Qt3DAnimation {
inline void QChannelMappingPrivate::updatePropertyNameTypeAndComponentCount()
{
    int type;
    int componentCount = 0;
    const char *propertyName = nullptr;

    if (!m_target || m_property.isNull()) {
         type = QMetaType::UnknownType;
    } else {
        const QMetaObject *mo = m_target->metaObject();
        const int propertyIndex = mo->indexOfProperty(m_property.toLocal8Bit());
        QMetaProperty mp = mo->property(propertyIndex);
        propertyName = mp.name();
        type = mp.userType();
        const QVariant currentValue = m_target->property(mp.name());
        if (type == QMetaType::QVariant) {
            if (currentValue.isValid()) {
                type = currentValue.userType();
            } else {
                qWarning("QChannelMapping: Attempted to target QVariant property with no value set. "
                         "Set a value first in order to be able to determine the type.");
            }
        }
        componentCount = componentCountForType(type, currentValue);
    }

    if (m_type != type) {
        m_type = type;
        update();
    }

    if (m_componentCount != componentCount) {
        m_componentCount = componentCount;
        update();
    }

    if (qstrcmp(m_propertyName, propertyName) != 0) {
        m_propertyName = propertyName;
        update();
    }
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QChannelMappingPrivate that Python can take functions over in. Every Qt3DAnimation::QChannelMappingPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DAnimation_QChannelMappingPrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DAnimation_QChannelMappingPrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QChannelMappingPrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QChannelMappingPrivate : public Qt3DAnimation::QChannelMappingPrivate {
public:
  using Qt3DAnimation::QChannelMappingPrivate::QChannelMappingPrivate;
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
      CuteQt3DAnimation_QChannelMappingPrivateCall0 call = reinterpret_cast<CuteQt3DAnimation_QChannelMappingPrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DAnimation_QChannelMappingPrivateCall1 call = reinterpret_cast<CuteQt3DAnimation_QChannelMappingPrivateCall1>(taken[1]);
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
      CuteQt3DAnimation_QChannelMappingPrivateCall2 call = reinterpret_cast<CuteQt3DAnimation_QChannelMappingPrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QChannelMappingPrivate::QChannelMappingPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMappingPrivate *ritual_ZN13Qt3DAnimation22QChannelMappingPrivateC1Ev() {
  return new CuteQt3DAnimation_QChannelMappingPrivate();
}

//  QChannelMapping *Qt3DAnimation::QChannelMappingPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QChannelMapping *ritual_ZN13Qt3DAnimation22QChannelMappingPrivate6q_funcEv(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return self->q_func();
}

//  const QChannelMapping *Qt3DAnimation::QChannelMappingPrivate::q_func()
//      const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QChannelMapping *ritual_ZNK13Qt3DAnimation22QChannelMappingPrivate6q_funcEv(
    const Qt3DAnimation::QChannelMappingPrivate *self) {
  return self->q_func();
}

//  a Python function taken by a CuteQt3DAnimation_QChannelMappingPrivate,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QChannelMappingPrivate(
    Qt3DAnimation::QChannelMappingPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QChannelMappingPrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>

//  reads the data member QString
//      Qt3DAnimation::QChannelMappingPrivate::m_channelName
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation22QChannelMappingPrivate13m_channelName(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return new QString(self->m_channelName);
}

//  writes the data member QString
//      Qt3DAnimation::QChannelMappingPrivate::m_channelName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QChannelMappingPrivate13m_channelName(
    Qt3DAnimation::QChannelMappingPrivate *self,
    const QString *value) {
  self->m_channelName = *value;
}

//  reads the data member Qt3DCore::QNode *
//      Qt3DAnimation::QChannelMappingPrivate::m_target
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_get_13Qt3DAnimation22QChannelMappingPrivate8m_target(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return self->m_target;
}

//  writes the data member Qt3DCore::QNode *
//      Qt3DAnimation::QChannelMappingPrivate::m_target
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QChannelMappingPrivate8m_target(
    Qt3DAnimation::QChannelMappingPrivate *self,
    Qt3DCore::QNode *value) {
  self->m_target = value;
}

//  reads the data member QString
//      Qt3DAnimation::QChannelMappingPrivate::m_property
extern "C" Q_DECL_EXPORT
QString *ritual_get_13Qt3DAnimation22QChannelMappingPrivate10m_property(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return new QString(self->m_property);
}

//  writes the data member QString
//      Qt3DAnimation::QChannelMappingPrivate::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QChannelMappingPrivate10m_property(
    Qt3DAnimation::QChannelMappingPrivate *self,
    const QString *value) {
  self->m_property = *value;
}

//  reads the data member const char *
//      Qt3DAnimation::QChannelMappingPrivate::m_propertyName
extern "C" Q_DECL_EXPORT
const char *ritual_get_13Qt3DAnimation22QChannelMappingPrivate14m_propertyName(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return self->m_propertyName;
}

//  writes the data member const char *
//      Qt3DAnimation::QChannelMappingPrivate::m_propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QChannelMappingPrivate14m_propertyName(
    Qt3DAnimation::QChannelMappingPrivate *self,
    const char *value) {
  self->m_propertyName = value;
}

//  reads the data member int Qt3DAnimation::QChannelMappingPrivate::m_type
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation22QChannelMappingPrivate6m_type(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return self->m_type;
}

//  writes the data member int Qt3DAnimation::QChannelMappingPrivate::m_type
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QChannelMappingPrivate6m_type(
    Qt3DAnimation::QChannelMappingPrivate *self,
    int value) {
  self->m_type = value;
}

//  reads the data member int
//      Qt3DAnimation::QChannelMappingPrivate::m_componentCount
extern "C" Q_DECL_EXPORT
int ritual_get_13Qt3DAnimation22QChannelMappingPrivate16m_componentCount(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  return self->m_componentCount;
}

//  writes the data member int
//      Qt3DAnimation::QChannelMappingPrivate::m_componentCount
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation22QChannelMappingPrivate16m_componentCount(
    Qt3DAnimation::QChannelMappingPrivate *self,
    int value) {
  self->m_componentCount = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void Qt3DAnimation::QChannelMappingPrivate::updatePropertyNameTypeAndComp
//      onentCount()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation22QChannelMappingPrivate39updatePropertyNameTypeAndComponentCountEv(
    Qt3DAnimation::QChannelMappingPrivate *self) {
  self->updatePropertyNameTypeAndComponentCount();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DAnimation::QChannelMappingPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QChannelMappingPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QChannelMappingPrivate>());
}
