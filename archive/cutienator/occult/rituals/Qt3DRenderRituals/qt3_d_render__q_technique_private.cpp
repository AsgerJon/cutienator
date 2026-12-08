//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/6.12.0/Qt3DRender/private/qtechnique_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <Qt3DRender/private/qt3drender_global_p.h>
#include <Qt3DRender/Qt3DRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/private/qtechnique_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DRender/qtechnique.h>
#include <Qt3DRender/private/qtechnique_p.h>
#include <Qt3DRender/qparameter.h>
#include <Qt3DRender/qgraphicsapifilter.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qt3d/src/render/materialsystem/qtechnique.cpp, line 16, as _ZN10Qt3DRender17QTechniquePrivateC1Ev
namespace Qt3DRender {
using namespace Qt3DCore;
inline QTechniquePrivate::QTechniquePrivate()
    : QNodePrivate()
{
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/materialsystem/qtechnique.cpp, line 21, as _ZN10Qt3DRender17QTechniquePrivateD1Ev
namespace Qt3DRender {
using namespace Qt3DCore;
inline QTechniquePrivate::~QTechniquePrivate()
{
}
}  // namespace Qt3DRender

//  from ../qt3d/src/render/materialsystem/qtechnique.cpp, line 201, as _ZN10Qt3DRender17QTechniquePrivate27_q_graphicsApiFilterChangedEv
namespace Qt3DRender {
using namespace Qt3DCore;
inline void QTechniquePrivate::_q_graphicsApiFilterChanged()
{
    update();
}
}  // namespace Qt3DRender
//  -----------------------------------------------------------------------

//  A Qt3DRender::QTechniquePrivate that Python can take functions over in. Every Qt3DRender::QTechniquePrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQt3DRender_QTechniquePrivateCall0)(const void *, Qt3DCore::QScene *, int *);
typedef void (*CuteQt3DRender_QTechniquePrivateCall1)(const void *, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQt3DRender_QTechniquePrivateCall2)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQt3DRender_QTechniquePrivate : public Qt3DRender::QTechniquePrivate {
public:
  using Qt3DRender::QTechniquePrivate::QTechniquePrivate;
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
      CuteQt3DRender_QTechniquePrivateCall0 call = reinterpret_cast<CuteQt3DRender_QTechniquePrivateCall0>(taken[0]);
      call(this, scene, &handled);
      if (handled) return;
    }
    Qt3DCore::QNodePrivate::setScene(scene);
  }

  //  void Qt3DCore::QNodePrivate::update()
  void update() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QTechniquePrivateCall1 call = reinterpret_cast<CuteQt3DRender_QTechniquePrivateCall1>(taken[1]);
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
      CuteQt3DRender_QTechniquePrivateCall2 call = reinterpret_cast<CuteQt3DRender_QTechniquePrivateCall2>(taken[2]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  Qt3DRender::QTechniquePrivate::QTechniquePrivate()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechniquePrivate *ritual_ZN10Qt3DRender17QTechniquePrivateC1Ev() {
  return new CuteQt3DRender_QTechniquePrivate();
}

//  Qt3DRender::QTechniquePrivate::~QTechniquePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QTechniquePrivateD1Ev(
    Qt3DRender::QTechniquePrivate *self) {
  delete self;
}

//  QTechnique *Qt3DRender::QTechniquePrivate::q_func()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTechnique *ritual_ZN10Qt3DRender17QTechniquePrivate6q_funcEv(
    Qt3DRender::QTechniquePrivate *self) {
  return self->q_func();
}

//  const QTechnique *Qt3DRender::QTechniquePrivate::q_func() const
extern "C" Q_DECL_EXPORT
const Qt3DRender::QTechnique *ritual_ZNK10Qt3DRender17QTechniquePrivate6q_funcEv(
    const Qt3DRender::QTechniquePrivate *self) {
  return self->q_func();
}

//  void Qt3DRender::QTechniquePrivate::_q_graphicsApiFilterChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender17QTechniquePrivate27_q_graphicsApiFilterChangedEv(
    Qt3DRender::QTechniquePrivate *self) {
  self->_q_graphicsApiFilterChanged();
}

//  a Python function taken by a CuteQt3DRender_QTechniquePrivate, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QTechniquePrivate(
    Qt3DRender::QTechniquePrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QTechniquePrivate *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <Qt3DRender/qfilterkey.h>
#include <Qt3DRender/qrenderpass.h>
#include <QtCore/qlist.h>

//  reads the data member QList<QFilterKey *>
//      Qt3DRender::QTechniquePrivate::m_filterKeys
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QFilterKey *> *ritual_get_10Qt3DRender17QTechniquePrivate12m_filterKeys(
    Qt3DRender::QTechniquePrivate *self) {
  return &self->m_filterKeys;
}

//  writes the data member QList<QFilterKey *>
//      Qt3DRender::QTechniquePrivate::m_filterKeys
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QTechniquePrivate12m_filterKeys(
    Qt3DRender::QTechniquePrivate *self,
    const QList<Qt3DRender::QFilterKey *> *value) {
  self->m_filterKeys = *value;
}

//  reads the data member QList<QParameter *>
//      Qt3DRender::QTechniquePrivate::m_parameters
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QParameter *> *ritual_get_10Qt3DRender17QTechniquePrivate12m_parameters(
    Qt3DRender::QTechniquePrivate *self) {
  return &self->m_parameters;
}

//  writes the data member QList<QParameter *>
//      Qt3DRender::QTechniquePrivate::m_parameters
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QTechniquePrivate12m_parameters(
    Qt3DRender::QTechniquePrivate *self,
    const QList<Qt3DRender::QParameter *> *value) {
  self->m_parameters = *value;
}

//  reads the data member QList<QRenderPass *>
//      Qt3DRender::QTechniquePrivate::m_renderPasses
extern "C" Q_DECL_EXPORT
QList<Qt3DRender::QRenderPass *> *ritual_get_10Qt3DRender17QTechniquePrivate14m_renderPasses(
    Qt3DRender::QTechniquePrivate *self) {
  return &self->m_renderPasses;
}

//  writes the data member QList<QRenderPass *>
//      Qt3DRender::QTechniquePrivate::m_renderPasses
extern "C" Q_DECL_EXPORT
void ritual_set_10Qt3DRender17QTechniquePrivate14m_renderPasses(
    Qt3DRender::QTechniquePrivate *self,
    const QList<Qt3DRender::QRenderPass *> *value) {
  self->m_renderPasses = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QTechniquePrivate, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QTechniquePrivate() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QTechniquePrivate>());
}
