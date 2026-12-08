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
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeMerge that Python can take functions over in. Every QSvgFeMerge
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeMergeCall0)(const void *, int *);
typedef const QImage * (*CuteQSvgFeMergeCall1)(const void *, const QMap<QString, QImage> *, QPainter *, const QRectF *, const QRectF *, int, int, int *);
typedef bool (*CuteQSvgFeMergeCall2)(const void *, int *);
typedef void (*CuteQSvgFeMergeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeMergeCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeMergeCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeMergeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeMergeCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeMergeCall8)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeMergeCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeMergeCall10)(const void *, int *);
class CuteQSvgFeMerge : public QSvgFeMerge {
public:
  using QSvgFeMerge::QSvgFeMerge;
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
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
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

  //  Type QSvgFeMerge::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall0 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSvgNode::Type>(cuteGiven);
    }
    return QSvgFeMerge::type();
  }

  //  QImage QSvgFeMerge::apply(const QMap<QString, QImage> &sources,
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
      CuteQSvgFeMergeCall1 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall1>(taken[1]);
      const QImage * cuteGiven = cuteCall(this, &sources, p, &itemBounds, &filterBounds, static_cast<int>(primitiveUnits), static_cast<int>(filterUnits), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeMerge::apply(sources, p, itemBounds, filterBounds, primitiveUnits, filterUnits);
  }

  //  bool QSvgFeMerge::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall2 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeMerge::requiresSourceAlpha();
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall3 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall3>(taken[3]);
      cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QSvgFeFilterPrimitive::drawCommand(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall4 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall4>(taken[4]);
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
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall5 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall5>(taken[5]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalFastBounds(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalBounds(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall6 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall6>(taken[6]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalBounds(a0, a1);
  }

  //  QRectF QSvgStructureNode::decoratedInternalBounds(QPainter *p,
  //      QSvgExtraStates &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall7 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall7>(taken[7]);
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
      CuteQSvgFeMergeCall8 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall8>(taken[8]);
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
      CuteQSvgFeMergeCall9 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSvgFeMergeCall10 cuteCall = reinterpret_cast<CuteQSvgFeMergeCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeMerge::QSvgFeMerge(QSvgNode *parent, const QString &input, const
//      QString &result, const QSvgRectF &rect)
extern "C" Q_DECL_EXPORT
QSvgFeMerge *ritual_ZN11QSvgFeMergeC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectF(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect) {
  return new CuteQSvgFeMerge(parent, *input, *result, *rect);
}

//  QSvgFeMerge::~QSvgFeMerge()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgFeMergeD1Ev(QSvgFeMerge *self) {
  delete self;
}

//  Type QSvgFeMerge::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgFeMerge4typeEv(const QSvgFeMerge *self) {
  return self->type();
}

//  QImage QSvgFeMerge::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK11QSvgFeMerge5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeMerge *self,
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

//  bool QSvgFeMerge::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgFeMerge19requiresSourceAlphaEv(
    const QSvgFeMerge *self) {
  return self->requiresSourceAlpha();
}

//  a Python function taken by a CuteQSvgFeMerge, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeMerge(
    QSvgFeMerge *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeMerge *>(self)->take(key, call);
}

//  Type QSvgFeMerge::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgFeMerge4typeEv(const QSvgFeMerge *self) {
  return self->QSvgFeMerge::type();
}

//  bool QSvgFeMerge::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgFeMerge19requiresSourceAlphaEv(
    const QSvgFeMerge *self) {
  return self->QSvgFeMerge::requiresSourceAlpha();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QImage QSvgFeMerge::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK11QSvgFeMerge5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeMerge *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->QSvgFeMerge::apply(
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

//  the QMetaType of QSvgFeMerge, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFeMerge() {
  return new QMetaType(QMetaType::fromType<QSvgFeMerge>());
}
