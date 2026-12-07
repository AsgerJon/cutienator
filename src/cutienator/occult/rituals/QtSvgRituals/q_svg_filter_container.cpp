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

//  A QSvgFilterContainer that Python can take functions over in. Every QSvgFilterContainer
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgFilterContainerCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFilterContainerCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgFilterContainerCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgFilterContainerCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFilterContainerCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFilterContainerCall5)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFilterContainerCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFilterContainerCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFilterContainerCall8)(const void *, int *);
class CuteQSvgFilterContainer : public QSvgFilterContainer {
public:
  using QSvgFilterContainer::QSvgFilterContainer;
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

  //  void QSvgFilterContainer::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgFilterContainerCall0 call = reinterpret_cast<CuteQSvgFilterContainerCall0>(taken[0]);
      call(this, a0, &a1, &handled);
      if (handled) return;
    }
    QSvgFilterContainer::drawCommand(a0, a1);
  }

  //  bool QSvgFilterContainer::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgFilterContainerCall1 call = reinterpret_cast<CuteQSvgFilterContainerCall1>(taken[1]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgFilterContainer::shouldDrawNode(a0, a1);
  }

  //  Type QSvgFilterContainer::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgFilterContainerCall2 call = reinterpret_cast<CuteQSvgFilterContainerCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgFilterContainer::type();
  }

  //  QRectF QSvgStructureNode::internalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgFilterContainerCall3 call = reinterpret_cast<CuteQSvgFilterContainerCall3>(taken[3]);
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
      CuteQSvgFilterContainerCall4 call = reinterpret_cast<CuteQSvgFilterContainerCall4>(taken[4]);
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
      CuteQSvgFilterContainerCall5 call = reinterpret_cast<CuteQSvgFilterContainerCall5>(taken[5]);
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
      CuteQSvgFilterContainerCall6 call = reinterpret_cast<CuteQSvgFilterContainerCall6>(taken[6]);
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
      CuteQSvgFilterContainerCall7 call = reinterpret_cast<CuteQSvgFilterContainerCall7>(taken[7]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgFilterContainerCall8 call = reinterpret_cast<CuteQSvgFilterContainerCall8>(taken[8]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFilterContainer::QSvgFilterContainer(QSvgNode *parent, const
//      QSvgRectF &bounds, QtSvg::UnitTypes filterUnits, QtSvg::UnitTypes
//      primitiveUnits)
extern "C" Q_DECL_EXPORT
QSvgFilterContainer *ritual_ZN19QSvgFilterContainerC1EP8QSvgNodeRK9QSvgRectFN5QtSvg9UnitTypesES6_(
    QSvgNode *parent,
    const QSvgRectF *bounds,
    QtSvg::UnitTypes filterUnits,
    QtSvg::UnitTypes primitiveUnits) {
  return new CuteQSvgFilterContainer(
      parent,
      *bounds,
      filterUnits,
      primitiveUnits);
}

//  QSvgFilterContainer::~QSvgFilterContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSvgFilterContainerD1Ev(QSvgFilterContainer *self) {
  delete self;
}

//  void QSvgFilterContainer::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSvgFilterContainer11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgFilterContainer *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  bool QSvgFilterContainer::shouldDrawNode(QPainter *a0, QSvgExtraStates
//      &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSvgFilterContainer14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgFilterContainer *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->shouldDrawNode(a0, *a1);
}

//  Type QSvgFilterContainer::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK19QSvgFilterContainer4typeEv(
    const QSvgFilterContainer *self) {
  return self->type();
}

//  QImage QSvgFilterContainer::applyFilter(const QImage &buffer, QPainter
//      *p, const QRectF &bounds) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK19QSvgFilterContainer11applyFilterERK6QImageP8QPainterRK6QRectF(
    const QSvgFilterContainer *self,
    const QImage *buffer,
    QPainter *p,
    const QRectF *bounds) {
  return new QImage(self->applyFilter(*buffer, p, *bounds));
}

//  void QSvgFilterContainer::setSupported(bool supported)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QSvgFilterContainer12setSupportedEb(
    QSvgFilterContainer *self,
    bool supported) {
  self->setSupported(supported);
}

//  bool QSvgFilterContainer::supported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QSvgFilterContainer9supportedEv(
    const QSvgFilterContainer *self) {
  return self->supported();
}

//  QRectF QSvgFilterContainer::filterRegion(const QRectF &itemBounds) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK19QSvgFilterContainer12filterRegionERK6QRectF(
    const QSvgFilterContainer *self,
    const QRectF *itemBounds) {
  return new QRectF(self->filterRegion(*itemBounds));
}

//  QSvgRectF QSvgFilterContainer::rect() const
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_ZNK19QSvgFilterContainer4rectEv(
    const QSvgFilterContainer *self) {
  return new QSvgRectF(self->rect());
}

//  QtSvg::UnitTypes QSvgFilterContainer::filterUnits() const
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_ZNK19QSvgFilterContainer11filterUnitsEv(
    const QSvgFilterContainer *self) {
  return self->filterUnits();
}

//  QtSvg::UnitTypes QSvgFilterContainer::primitiveUnits() const
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_ZNK19QSvgFilterContainer14primitiveUnitsEv(
    const QSvgFilterContainer *self) {
  return self->primitiveUnits();
}

//  a Python function taken by a CuteQSvgFilterContainer, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFilterContainer(
    QSvgFilterContainer *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFilterContainer *>(self)->take(key, call);
}

//  Type QSvgFilterContainer::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK19QSvgFilterContainer4typeEv(
    const QSvgFilterContainer *self) {
  return self->QSvgFilterContainer::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSvgRectF QSvgFilterContainer::m_rect
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_get_19QSvgFilterContainer6m_rect(
    QSvgFilterContainer *self) {
  return &self->m_rect;
}

//  writes the data member QSvgRectF QSvgFilterContainer::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgFilterContainer6m_rect(
    QSvgFilterContainer *self,
    const QSvgRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QtSvg::UnitTypes QSvgFilterContainer::m_filterUnits
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_get_19QSvgFilterContainer13m_filterUnits(
    QSvgFilterContainer *self) {
  return self->m_filterUnits;
}

//  writes the data member QtSvg::UnitTypes
//      QSvgFilterContainer::m_filterUnits
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgFilterContainer13m_filterUnits(
    QSvgFilterContainer *self,
    QtSvg::UnitTypes value) {
  self->m_filterUnits = value;
}

//  reads the data member QtSvg::UnitTypes
//      QSvgFilterContainer::m_primitiveUnits
extern "C" Q_DECL_EXPORT
QtSvg::UnitTypes ritual_get_19QSvgFilterContainer16m_primitiveUnits(
    QSvgFilterContainer *self) {
  return self->m_primitiveUnits;
}

//  writes the data member QtSvg::UnitTypes
//      QSvgFilterContainer::m_primitiveUnits
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgFilterContainer16m_primitiveUnits(
    QSvgFilterContainer *self,
    QtSvg::UnitTypes value) {
  self->m_primitiveUnits = value;
}

//  reads the data member bool QSvgFilterContainer::m_supported
extern "C" Q_DECL_EXPORT
bool ritual_get_19QSvgFilterContainer11m_supported(
    QSvgFilterContainer *self) {
  return self->m_supported;
}

//  writes the data member bool QSvgFilterContainer::m_supported
extern "C" Q_DECL_EXPORT
void ritual_set_19QSvgFilterContainer11m_supported(
    QSvgFilterContainer *self,
    bool value) {
  self->m_supported = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgFilterContainer::drawCommand(QPainter *a0, QSvgExtraStates &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN19QSvgFilterContainer11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgFilterContainer *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgFilterContainer::drawCommand(a0, *a1);
}

//  bool QSvgFilterContainer::shouldDrawNode(QPainter *a0, QSvgExtraStates
//      &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK19QSvgFilterContainer14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgFilterContainer *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->QSvgFilterContainer::shouldDrawNode(a0, *a1);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFilterContainer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFilterContainer() {
  return new QMetaType(QMetaType::fromType<QSvgFilterContainer>());
}
