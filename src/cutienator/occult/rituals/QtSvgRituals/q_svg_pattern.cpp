//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgstructure_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstructure_p.h>
#include <QtSvg/private/qsvghelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qtransform.h>
#include <QtGui/qimage.h>
#include <QtCore/qsize.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#include <QtGui/QImage>
#include <QtCore/QSize>
#include <utility>

//  A QSvgPattern that Python can take functions over in. Every QSvgPattern
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgPatternCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPatternCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgPatternCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgPatternCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPatternCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPatternCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPatternCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgPatternCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgPatternCall8)(const void *, int *);
class CuteQSvgPattern : public QSvgPattern {
public:
  using QSvgPattern::QSvgPattern;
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

  //  void QSvgPattern::drawCommand(QPainter *a0, QSvgExtraStates &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgPatternCall0 call = reinterpret_cast<CuteQSvgPatternCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgPattern::drawCommand(a0, a1);
  }

  //  bool QSvgPattern::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1)
  //      const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgPatternCall1 call = reinterpret_cast<CuteQSvgPatternCall1>(taken[1]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgPattern::shouldDrawNode(a0, a1);
  }

  //  Type QSvgPattern::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgPatternCall2 call = reinterpret_cast<CuteQSvgPatternCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgPattern::type();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgPatternCall3 call = reinterpret_cast<CuteQSvgPatternCall3>(taken[3]);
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
      CuteQSvgPatternCall4 call = reinterpret_cast<CuteQSvgPatternCall4>(taken[4]);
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
      CuteQSvgPatternCall5 call = reinterpret_cast<CuteQSvgPatternCall5>(taken[5]);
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
      CuteQSvgPatternCall6 call = reinterpret_cast<CuteQSvgPatternCall6>(taken[6]);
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
      CuteQSvgPatternCall7 call = reinterpret_cast<CuteQSvgPatternCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgPatternCall8 call = reinterpret_cast<CuteQSvgPatternCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgPattern::QSvgPattern(QSvgNode *parent, QSvgRectF bounds, QRectF
//      viewBox, QtSvg::UnitTypes contentUnits, QTransform transform)
extern "C" Q_DECL_EXPORT
QSvgPattern *ritual_ZN11QSvgPatternC1EP8QSvgNode9QSvgRectF6QRectFN5QtSvg9UnitTypesE10QTransform(
    QSvgNode *parent,
    const QSvgRectF *bounds,
    const QRectF *viewBox,
    QtSvg::UnitTypes contentUnits,
    const QTransform *transform) {
  return new CuteQSvgPattern(
      parent,
      *bounds,
      *viewBox,
      contentUnits,
      *transform);
}

//  QSvgPattern::~QSvgPattern()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgPatternD1Ev(QSvgPattern *self) {
  delete self;
}

//  void QSvgPattern::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgPattern11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPattern *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  bool QSvgPattern::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgPattern14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgPattern *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->shouldDrawNode(a0, *a1);
}

//  QImage QSvgPattern::patternImage(QPainter *p, QSvgExtraStates &states,
//      const QSvgNode *patternElement)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QSvgPattern12patternImageEP8QPainterR15QSvgExtraStatesPK8QSvgNode(
    QSvgPattern *self,
    QPainter *p,
    QSvgExtraStates *states,
    const QSvgNode *patternElement) {
  return new QImage(self->patternImage(p, *states, patternElement));
}

//  Type QSvgPattern::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgPattern4typeEv(const QSvgPattern *self) {
  return self->type();
}

//  const QTransform &QSvgPattern::appliedTransform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK11QSvgPattern16appliedTransformEv(
    const QSvgPattern *self) {
  return new QTransform(self->appliedTransform());
}

//  const QTransform &QSvgPattern::transform() const
extern "C" Q_DECL_EXPORT
QTransform *ritual_ZNK11QSvgPattern9transformEv(const QSvgPattern *self) {
  return new QTransform(self->transform());
}

//  const QSvgRectF &QSvgPattern::rect() const
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_ZNK11QSvgPattern4rectEv(const QSvgPattern *self) {
  return new QSvgRectF(self->rect());
}

//  const QRectF &QSvgPattern::viewBox() const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK11QSvgPattern7viewBoxEv(const QSvgPattern *self) {
  return new QRectF(self->viewBox());
}

//  QtSvg::UnitTypes QSvgPattern::contentUnits() const
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_ZNK11QSvgPattern12contentUnitsEv(
    const QSvgPattern *self) {
  return self->contentUnits();
}

//  QImage QSvgPattern::renderPattern(QSize size, std::pair<qreal, qreal>
//      contentScale, const QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN11QSvgPattern13renderPatternE5QSizeSt4pairIddERK15QSvgExtraStates(
    QSvgPattern *self,
    const QSize *size,
    const std::pair<qreal, qreal> *contentScale,
    const QSvgExtraStates *states) {
  return new QImage(self->renderPattern(*size, *contentScale, *states));
}

//  void QSvgPattern::calculateAppliedTransform(QTransform &worldTransform,
//      QRectF peLocalBB, QSize imageSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgPattern25calculateAppliedTransformER10QTransform6QRectF5QSize(
    QSvgPattern *self,
    QTransform *worldTransform,
    const QRectF *peLocalBB,
    const QSize *imageSize) {
  self->calculateAppliedTransform(*worldTransform, *peLocalBB, *imageSize);
}

//  a Python function taken by a CuteQSvgPattern, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgPattern(
    QSvgPattern *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgPattern *>(self)->take(key, call);
}

//  Type QSvgPattern::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgPattern4typeEv(const QSvgPattern *self) {
  return self->QSvgPattern::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QTransform QSvgPattern::m_appliedTransform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_11QSvgPattern18m_appliedTransform(QSvgPattern *self) {
  return &self->m_appliedTransform;
}

//  writes the data member QTransform QSvgPattern::m_appliedTransform
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPattern18m_appliedTransform(
    QSvgPattern *self,
    const QTransform *value) {
  self->m_appliedTransform = *value;
}

//  reads the data member QSvgRectF QSvgPattern::m_rect
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_get_11QSvgPattern6m_rect(QSvgPattern *self) {
  return &self->m_rect;
}

//  writes the data member QSvgRectF QSvgPattern::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPattern6m_rect(
    QSvgPattern *self,
    const QSvgRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QRectF QSvgPattern::m_viewBox
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_11QSvgPattern9m_viewBox(QSvgPattern *self) {
  return &self->m_viewBox;
}

//  writes the data member QRectF QSvgPattern::m_viewBox
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPattern9m_viewBox(
    QSvgPattern *self,
    const QRectF *value) {
  self->m_viewBox = *value;
}

//  reads the data member QtSvg::UnitTypes QSvgPattern::m_contentUnits
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_get_11QSvgPattern14m_contentUnits(
    QSvgPattern *self) {
  return self->m_contentUnits;
}

//  writes the data member QtSvg::UnitTypes QSvgPattern::m_contentUnits
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPattern14m_contentUnits(
    QSvgPattern *self,
    QtSvg::UnitTypes value) {
  self->m_contentUnits = value;
}

//  reads the data member bool QSvgPattern::m_isRendering
extern "C" Q_DECL_EXPORT
bool ritual_get_11QSvgPattern13m_isRendering(QSvgPattern *self) {
  return self->m_isRendering;
}

//  writes the data member bool QSvgPattern::m_isRendering
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPattern13m_isRendering(QSvgPattern *self, bool value) {
  self->m_isRendering = value;
}

//  reads the data member QTransform QSvgPattern::m_transform
extern "C" Q_DECL_EXPORT
QTransform *ritual_get_11QSvgPattern11m_transform(QSvgPattern *self) {
  return &self->m_transform;
}

//  writes the data member QTransform QSvgPattern::m_transform
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgPattern11m_transform(
    QSvgPattern *self,
    const QTransform *value) {
  self->m_transform = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgPattern::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QSvgPattern11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgPattern *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgPattern::drawCommand(a0, *a1);
}

//  bool QSvgPattern::shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgPattern14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgPattern *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->QSvgPattern::shouldDrawNode(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgPattern, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgPattern() {
  return new QMetaType(QMetaType::fromType<QSvgPattern>());
}
