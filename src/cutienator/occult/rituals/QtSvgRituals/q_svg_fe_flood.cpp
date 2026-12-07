//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvghelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qcolor.h>
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeFlood that Python can take functions over in. Every QSvgFeFlood
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeFloodCall0)(const void *, int *);
typedef const QImage * (*CuteQSvgFeFloodCall1)(const void *, const QMap<QString, QImage> *, QPainter *, const QRectF *, const QRectF *, int, int, int *);
typedef void (*CuteQSvgFeFloodCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFloodCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeFloodCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeFloodCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFloodCall6)(const void *, int *);
typedef const QRectF * (*CuteQSvgFeFloodCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFloodCall8)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeFloodCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFloodCall10)(const void *, int *);
class CuteQSvgFeFlood : public QSvgFeFlood {
public:
  using QSvgFeFlood::QSvgFeFlood;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[10] = call;
      return true;
    }
    return false;
  }

  //  Type QSvgFeFlood::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall0 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSvgNode::Type>(cuteGiven);
    }
    return QSvgFeFlood::type();
  }

  //  QImage QSvgFeFlood::apply(const QMap<QString, QImage> &sources,
  //      QPainter *p, const QRectF &itemBounds, const QRectF
  //      &filterBounds, QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes
  //      filterUnits) const
  QImage apply(
      const QMap<QString, QImage> &sources,
      QPainter *p,
      const QRectF &itemBounds,
      const QRectF &filterBounds,
      QtSvg::UnitTypes primitiveUnits,
      QtSvg::UnitTypes filterUnits) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall1 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall1>(taken[1]);
      const QImage * cuteGiven = cuteCall(this, &sources, p, &itemBounds, &filterBounds, static_cast<int>(primitiveUnits), static_cast<int>(filterUnits), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFlood::apply(sources, p, itemBounds, filterBounds, primitiveUnits, filterUnits);
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall2 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall2>(taken[2]);
      cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QSvgFeFilterPrimitive::drawCommand(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall3 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeFilterPrimitive::shouldDrawNode(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalFastBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalFastBounds(
      QPainter *a0,
      QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall4 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall4>(taken[4]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalFastBounds(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalBounds(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall5 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall5>(taken[5]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalBounds(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall6 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeFilterPrimitive::requiresSourceAlpha();
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall7 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall7>(taken[7]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgStructureNode::decoratedInternalBounds(p, states);
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall8 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall8>(taken[8]);
      bool cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall9 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSvgFeFloodCall10 cuteCall = reinterpret_cast<CuteQSvgFeFloodCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeFlood::QSvgFeFlood(QSvgNode *parent, const QString &input, const
//      QString &result, const QSvgRectF &rect, const QColor &color)
extern "C" Q_DECL_EXPORT
QSvgFeFlood *ritual_ZN11QSvgFeFloodC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectFRK6QColor(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect,
    const QColor *color) {
  return new CuteQSvgFeFlood(parent, *input, *result, *rect, *color);
}

//  QSvgFeFlood::~QSvgFeFlood()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgFeFloodD1Ev(QSvgFeFlood *self) {
  delete self;
}

//  Type QSvgFeFlood::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgFeFlood4typeEv(const QSvgFeFlood *self) {
  return self->type();
}

//  QImage QSvgFeFlood::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK11QSvgFeFlood5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeFlood *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->apply(
          *sources,
          p,
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  QColor QSvgFeFlood::color() const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK11QSvgFeFlood5colorEv(const QSvgFeFlood *self) {
  return new QColor(self->color());
}

//  a Python function taken by a CuteQSvgFeFlood, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeFlood(
    QSvgFeFlood *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeFlood *>(self)->take(key, call);
}

//  Type QSvgFeFlood::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgFeFlood4typeEv(const QSvgFeFlood *self) {
  return self->QSvgFeFlood::type();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QColor QSvgFeFlood::m_color
extern "C" Q_DECL_EXPORT
QColor *ritual_get_11QSvgFeFlood7m_color(QSvgFeFlood *self) {
  return &self->m_color;
}

//  writes the data member QColor QSvgFeFlood::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgFeFlood7m_color(
    QSvgFeFlood *self,
    const QColor *value) {
  self->m_color = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QImage QSvgFeFlood::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK11QSvgFeFlood5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeFlood *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->QSvgFeFlood::apply(
          *sources,
          p,
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFeFlood, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFeFlood() {
  return new QMetaType(QMetaType::fromType<QSvgFeFlood>());
}
