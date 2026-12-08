//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstructure_p.h>
#include <QtSvg/private/qsvghelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSvgMask that Python can take functions over in. Every QSvgMask
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgMaskCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgMaskCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgMaskCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgMaskCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgMaskCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgMaskCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgMaskCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgMaskCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgMaskCall8)(const void *, int *);
class CuteQSvgMask : public QSvgMask {
public:
  using QSvgMask::QSvgMask;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void QSvgMask::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgMaskCall0 call = reinterpret_cast<CuteQSvgMaskCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgMask::drawCommand(a0, a1);
  }

  //  bool QSvgMask::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1)
  //      const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgMaskCall1 call = reinterpret_cast<CuteQSvgMaskCall1>(taken[1]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgMask::shouldDrawNode(a0, a1);
  }

  //  Type QSvgMask::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgMaskCall2 call = reinterpret_cast<CuteQSvgMaskCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgMask::type();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgMaskCall3 call = reinterpret_cast<CuteQSvgMaskCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::internalBounds(p, states);
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgMaskCall4 call = reinterpret_cast<CuteQSvgMaskCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgStructureNode::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgMaskCall5 call = reinterpret_cast<CuteQSvgMaskCall5>(taken[5]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgMaskCall6 call = reinterpret_cast<CuteQSvgMaskCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgMaskCall7 call = reinterpret_cast<CuteQSvgMaskCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgMaskCall8 call = reinterpret_cast<CuteQSvgMaskCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgMask::QSvgMask(QSvgNode *parent, QSvgRectF bounds, QtSvg::UnitTypes
//      contentsUnits)
extern "C" Q_DECL_EXPORT
QSvgMask *ritual_ZN8QSvgMaskC1EP8QSvgNode9QSvgRectFN5QtSvg9UnitTypesE(
    QSvgNode *parent,
    const QSvgRectF *bounds,
    QtSvg::UnitTypes contentsUnits) {
  return new CuteQSvgMask(parent, *bounds, contentsUnits);
}

//  QSvgMask::~QSvgMask()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgMaskD1Ev(QSvgMask *self) {
  delete self;
}

//  void QSvgMask::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgMask11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgMask *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  bool QSvgMask::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgMask14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgMask *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->shouldDrawNode(a0, *a1);
}

//  Type QSvgMask::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK8QSvgMask4typeEv(const QSvgMask *self) {
  return self->type();
}

//  QImage QSvgMask::createMask(QPainter *p, QSvgExtraStates &states,
//      QSvgNode *targetNode, QRectF *globalRect) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK8QSvgMask10createMaskEP8QPainterR15QSvgExtraStatesP8QSvgNodeP6QRectF(
    const QSvgMask *self,
    QPainter *p,
    QSvgExtraStates *states,
    QSvgNode *targetNode,
    QRectF *globalRect) {
  return new QImage(self->createMask(p, *states, targetNode, globalRect));
}

//  QImage QSvgMask::createMask(QPainter *p, QSvgExtraStates &states, const
//      QRectF &localRect, QRectF *globalRect) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK8QSvgMask10createMaskEP8QPainterR15QSvgExtraStatesRK6QRectFPS4_(
    const QSvgMask *self,
    QPainter *p,
    QSvgExtraStates *states,
    const QRectF *localRect,
    QRectF *globalRect) {
  return new QImage(self->createMask(p, *states, *localRect, globalRect));
}

//  QSvgRectF QSvgMask::rect() const
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_ZNK8QSvgMask4rectEv(const QSvgMask *self) {
  return new QSvgRectF(self->rect());
}

//  QtSvg::UnitTypes QSvgMask::contentUnits() const
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_ZNK8QSvgMask12contentUnitsEv(const QSvgMask *self) {
  return self->contentUnits();
}

//  a Python function taken by a CuteQSvgMask, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgMask(QSvgMask *self, const char *key, void *call) {
  return static_cast<CuteQSvgMask *>(self)->take(key, call);
}

//  Type QSvgMask::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK8QSvgMask4typeEv(const QSvgMask *self) {
  return self->QSvgMask::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSvgRectF QSvgMask::m_rect
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_get_8QSvgMask6m_rect(QSvgMask *self) {
  return &self->m_rect;
}

//  writes the data member QSvgRectF QSvgMask::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgMask6m_rect(QSvgMask *self, const QSvgRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QtSvg::UnitTypes QSvgMask::m_contentUnits
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_get_8QSvgMask14m_contentUnits(QSvgMask *self) {
  return self->m_contentUnits;
}

//  writes the data member QtSvg::UnitTypes QSvgMask::m_contentUnits
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgMask14m_contentUnits(
    QSvgMask *self,
    QtSvg::UnitTypes value) {
  self->m_contentUnits = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgMask::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN8QSvgMask11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgMask *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgMask::drawCommand(a0, *a1);
}

//  bool QSvgMask::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgMask14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgMask *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->QSvgMask::shouldDrawNode(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgMask, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgMask() {
  return new QMetaType(QMetaType::fromType<QSvgMask>());
}
