//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/6.12.0/Qt3DAnimation/private/qmorphtarget_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <Qt3DAnimation/private/qt3danimation_global_p.h>
#include <Qt3DAnimation/Qt3DAnimation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/private/qmorphtarget_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DAnimation/qmorphtarget.h>
#include "Qt3DAnimation/private/qmorphtarget_p.h"
#include <cstring>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/animation/frontend/qmorphtarget.cpp, line 60, as _ZN13Qt3DAnimation19QMorphTargetPrivateC1Ev
namespace Qt3DAnimation {
inline QMorphTargetPrivate::QMorphTargetPrivate()
    : QObjectPrivate()
{

}
}  // namespace Qt3DAnimation

//  from ../qt3d/src/animation/frontend/qmorphtarget.cpp, line 66, as _ZN13Qt3DAnimation19QMorphTargetPrivate20updateAttributeNamesEv
namespace Qt3DAnimation {
inline void QMorphTargetPrivate::updateAttributeNames()
{
    m_attributeNames.clear();
    for (const Qt3DCore::QAttribute *attr : std::as_const(m_targetAttributes))
        m_attributeNames.push_back(attr->name());
}
}  // namespace Qt3DAnimation
//  -----------------------------------------------------------------------

//  A Qt3DAnimation::QMorphTargetPrivate that Python can take functions over in. Every Qt3DAnimation::QMorphTargetPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DAnimation_QMorphTargetPrivateCall0)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DAnimation_QMorphTargetPrivate : public Qt3DAnimation::QMorphTargetPrivate {
public:
  using Qt3DAnimation::QMorphTargetPrivate::QMorphTargetPrivate;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQt3DAnimation_QMorphTargetPrivateCall0 cuteCall = reinterpret_cast<CuteQt3DAnimation_QMorphTargetPrivateCall0>(taken[0]);
      cuteCall(this, &a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DAnimation::QMorphTargetPrivate::QMorphTargetPrivate()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTargetPrivate *ritual_ZN13Qt3DAnimation19QMorphTargetPrivateC1Ev() {
  return new CuteQt3DAnimation_QMorphTargetPrivate();
}

//  void Qt3DAnimation::QMorphTargetPrivate::updateAttributeNames()
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation19QMorphTargetPrivate20updateAttributeNamesEv(
    Qt3DAnimation::QMorphTargetPrivate *self) {
  self->updateAttributeNames();
}

//  QMorphTarget *Qt3DAnimation::QMorphTargetPrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_ZN13Qt3DAnimation19QMorphTargetPrivate6q_funcEv(
    Qt3DAnimation::QMorphTargetPrivate *self) {
  return self->q_func();
}

//  const QMorphTarget *Qt3DAnimation::QMorphTargetPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QMorphTarget *ritual_ZNK13Qt3DAnimation19QMorphTargetPrivate6q_funcEv(
    const Qt3DAnimation::QMorphTargetPrivate *self) {
  return self->q_func();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qstring.h>
#include <Qt3DCore/qattribute.h>
#include <QtCore/qlist.h>

//  reads the data member QStringList
//      Qt3DAnimation::QMorphTargetPrivate::m_attributeNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13Qt3DAnimation19QMorphTargetPrivate16m_attributeNames(
    Qt3DAnimation::QMorphTargetPrivate *self) {
  return &self->m_attributeNames;
}

//  writes the data member QStringList
//      Qt3DAnimation::QMorphTargetPrivate::m_attributeNames
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QMorphTargetPrivate16m_attributeNames(
    Qt3DAnimation::QMorphTargetPrivate *self,
    const QList<QString> *value) {
  self->m_attributeNames = *value;
}

//  reads the data member QList<Qt3DCore::QAttribute *>
//      Qt3DAnimation::QMorphTargetPrivate::m_targetAttributes
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAttribute *> *ritual_get_13Qt3DAnimation19QMorphTargetPrivate18m_targetAttributes(
    Qt3DAnimation::QMorphTargetPrivate *self) {
  return &self->m_targetAttributes;
}

//  writes the data member QList<Qt3DCore::QAttribute *>
//      Qt3DAnimation::QMorphTargetPrivate::m_targetAttributes
extern "C" Q_DECL_EXPORT
void ritual_set_13Qt3DAnimation19QMorphTargetPrivate18m_targetAttributes(
    Qt3DAnimation::QMorphTargetPrivate *self,
    const QList<Qt3DCore::QAttribute *> *value) {
  self->m_targetAttributes = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  a Python function taken by a CuteQt3DAnimation_QMorphTargetPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DAnimation_QMorphTargetPrivate(
    Qt3DAnimation::QMorphTargetPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DAnimation_QMorphTargetPrivate *>(self)->take(key, call);
}

//  the QMetaType of Qt3DAnimation::QMorphTargetPrivate, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DAnimation_QMorphTargetPrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DAnimation::QMorphTargetPrivate>());
}
