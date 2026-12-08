//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/6.12.0/QtQuick/private/qsgbatchrenderer_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtQuick/private/qtquickglobal_p.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qsgbatchrenderer_p.h>
#include <QtCore/qmath.h>
#include <QtCore/QElapsedTimer>
#include <QtCore/QtNumeric>
#include <QtGui/QGuiApplication>
#include <QtCore/private/qnumeric_p.h>
#include <QtQuick/private/qsgmaterialshader_p.h>
#include <QtQuick/private/qsgrhivisualizer_p.h>
#include <QtQuick/private/qsgnode_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 48, as local:qsgbatchrenderer.cpp:SHADOWNODE_TRAVERSE
#define SHADOWNODE_TRAVERSE(NODE) for (Node *child = NODE->firstChild(); child; child = child->sibling())

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 4327, as local:qsgbatchrenderer.cpp:QSGNODE_DIRTY_PARENT
#define QSGNODE_DIRTY_PARENT (QSGNode::DirtyNodeAdded \

//  from ../qtdeclarative/src/quick/scenegraph/coreapi/qsgbatchrenderer.cpp, line 4323, as _ZN16QSGBatchRenderer10VisualizerD2Ev
namespace QSGBatchRenderer {
inline Visualizer::~Visualizer()
{
}
}  // namespace QSGBatchRenderer
//  -----------------------------------------------------------------------

//  A QSGBatchRenderer::Visualizer that Python can take functions over in. Every QSGBatchRenderer::Visualizer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSGBatchRenderer_VisualizerCall0)(const void *, QSGBatchRenderer::Node *, uint, int *);
typedef void (*CuteQSGBatchRenderer_VisualizerCall1)(const void *, int *);
typedef void (*CuteQSGBatchRenderer_VisualizerCall2)(const void *, int *);
typedef void (*CuteQSGBatchRenderer_VisualizerCall3)(const void *, int *);
class CuteQSGBatchRenderer_Visualizer : public QSGBatchRenderer::Visualizer {
public:
  using QSGBatchRenderer::Visualizer::Visualizer;
  void *taken[4] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN16QSGBatchRenderer10Visualizer23visualizeChangesPrepareEPNS_4NodeEj")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGBatchRenderer10Visualizer16prepareVisualizeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGBatchRenderer10Visualizer9visualizeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QSGBatchRenderer10Visualizer16releaseResourcesEv")) {
      taken[3] = call;
      return true;
    }
    return false;
  }

  //  void QSGBatchRenderer::Visualizer::visualizeChangesPrepare(Node *n,
  //      uint parentChanges)
  void visualizeChangesPrepare(
      QSGBatchRenderer::Node *n,
      uint parentChanges) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSGBatchRenderer_VisualizerCall0 call = reinterpret_cast<CuteQSGBatchRenderer_VisualizerCall0>(taken[0]);
      call(this, n, parentChanges, &handled);
      if (handled) return;
    }
    QSGBatchRenderer::Visualizer::visualizeChangesPrepare(n, parentChanges);
  }

  //  void QSGBatchRenderer::Visualizer::prepareVisualize()
  void prepareVisualize() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSGBatchRenderer_VisualizerCall1 call = reinterpret_cast<CuteQSGBatchRenderer_VisualizerCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QSGBatchRenderer::Visualizer::visualize()
  void visualize() override {
    if (taken[2]) {
      int handled = 0;
      CuteQSGBatchRenderer_VisualizerCall2 call = reinterpret_cast<CuteQSGBatchRenderer_VisualizerCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
  }

  //  void QSGBatchRenderer::Visualizer::releaseResources()
  void releaseResources() override {
    if (taken[3]) {
      int handled = 0;
      CuteQSGBatchRenderer_VisualizerCall3 call = reinterpret_cast<CuteQSGBatchRenderer_VisualizerCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
  }
};

//  QSGBatchRenderer::Visualizer::~Visualizer()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer10VisualizerD1Ev(
    QSGBatchRenderer::Visualizer *self) {
  delete self;
}

//  VisualizeMode QSGBatchRenderer::Visualizer::mode() const
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Visualizer::VisualizeMode ritual_ZNK16QSGBatchRenderer10Visualizer4modeEv(
    const QSGBatchRenderer::Visualizer *self) {
  return self->mode();
}

//  void QSGBatchRenderer::Visualizer::setMode(VisualizeMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer10Visualizer7setModeENS0_13VisualizeModeE(
    QSGBatchRenderer::Visualizer *self,
    QSGBatchRenderer::Visualizer::VisualizeMode mode) {
  self->setMode(mode);
}

//  void QSGBatchRenderer::Visualizer::visualizeChangesPrepare(Node *n, uint
//      parentChanges)
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer10Visualizer23visualizeChangesPrepareEPNS_4NodeEj(
    QSGBatchRenderer::Visualizer *self,
    QSGBatchRenderer::Node *n,
    uint parentChanges) {
  self->visualizeChangesPrepare(n, parentChanges);
}

//  void QSGBatchRenderer::Visualizer::prepareVisualize()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer10Visualizer16prepareVisualizeEv(
    QSGBatchRenderer::Visualizer *self) {
  self->prepareVisualize();
}

//  void QSGBatchRenderer::Visualizer::visualize()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer10Visualizer9visualizeEv(
    QSGBatchRenderer::Visualizer *self) {
  self->visualize();
}

//  void QSGBatchRenderer::Visualizer::releaseResources()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QSGBatchRenderer10Visualizer16releaseResourcesEv(
    QSGBatchRenderer::Visualizer *self) {
  self->releaseResources();
}

//  a Python function taken by a CuteQSGBatchRenderer_Visualizer, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGBatchRenderer_Visualizer(
    QSGBatchRenderer::Visualizer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGBatchRenderer_Visualizer *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member Renderer * QSGBatchRenderer::Visualizer::m_renderer
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Renderer *ritual_get_16QSGBatchRenderer10Visualizer10m_renderer(
    QSGBatchRenderer::Visualizer *self) {
  return self->m_renderer;
}

//  writes the data member Renderer *
//      QSGBatchRenderer::Visualizer::m_renderer
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer10Visualizer10m_renderer(
    QSGBatchRenderer::Visualizer *self,
    QSGBatchRenderer::Renderer *value) {
  self->m_renderer = value;
}

//  reads the data member VisualizeMode
//      QSGBatchRenderer::Visualizer::m_visualizeMode
extern "C" Q_DECL_EXPORT
QSGBatchRenderer::Visualizer::VisualizeMode ritual_get_16QSGBatchRenderer10Visualizer15m_visualizeMode(
    QSGBatchRenderer::Visualizer *self) {
  return self->m_visualizeMode;
}

//  writes the data member VisualizeMode
//      QSGBatchRenderer::Visualizer::m_visualizeMode
extern "C" Q_DECL_EXPORT
void ritual_set_16QSGBatchRenderer10Visualizer15m_visualizeMode(
    QSGBatchRenderer::Visualizer *self,
    QSGBatchRenderer::Visualizer::VisualizeMode value) {
  self->m_visualizeMode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGBatchRenderer::Visualizer, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGBatchRenderer_Visualizer() {
  return new QMetaType(QMetaType::fromType<QSGBatchRenderer::Visualizer>());
}
