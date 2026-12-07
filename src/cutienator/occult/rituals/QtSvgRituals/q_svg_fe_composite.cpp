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
#include <QtGui/qvectornd.h>
#include <QtGui/qimage.h>
#include <QtCore/qrect.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeComposite that Python can take functions over in. Every QSvgFeComposite
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeCompositeCall0)(const void *, int *);
typedef const QImage * (*CuteQSvgFeCompositeCall1)(const void *, const QMap<QString, QImage> *, QPainter *, const QRectF *, const QRectF *, int, int, int *);
typedef bool (*CuteQSvgFeCompositeCall2)(const void *, int *);
typedef void (*CuteQSvgFeCompositeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeCompositeCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeCompositeCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeCompositeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeCompositeCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeCompositeCall8)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeCompositeCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeCompositeCall10)(const void *, int *);
class CuteQSvgFeComposite : public QSvgFeComposite {
public:
  using QSvgFeComposite::QSvgFeComposite;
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

  //  Type QSvgFeComposite::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSvgFeCompositeCall0 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSvgNode::Type>(cuteGiven);
    }
    return QSvgFeComposite::type();
  }

  //  QImage QSvgFeComposite::apply(const QMap<QString, QImage> &sources,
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
      CuteQSvgFeCompositeCall1 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall1>(taken[1]);
      const QImage * cuteGiven = cuteCall(this, &sources, p, &itemBounds, &filterBounds, static_cast<int>(primitiveUnits), static_cast<int>(filterUnits), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeComposite::apply(sources, p, itemBounds, filterBounds, primitiveUnits, filterUnits);
  }

  //  bool QSvgFeComposite::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSvgFeCompositeCall2 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeComposite::requiresSourceAlpha();
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSvgFeCompositeCall3 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall3>(taken[3]);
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
      CuteQSvgFeCompositeCall4 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall4>(taken[4]);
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
      CuteQSvgFeCompositeCall5 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall5>(taken[5]);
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
      CuteQSvgFeCompositeCall6 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall6>(taken[6]);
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
      CuteQSvgFeCompositeCall7 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall7>(taken[7]);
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
      CuteQSvgFeCompositeCall8 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall8>(taken[8]);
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
      CuteQSvgFeCompositeCall9 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSvgFeCompositeCall10 cuteCall = reinterpret_cast<CuteQSvgFeCompositeCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeComposite::QSvgFeComposite(QSvgNode *parent, const QString &input,
//      const QString &result, const QSvgRectF &rect, const QString &input2,
//      Operator op, const QVector4D &k)
extern "C" Q_DECL_EXPORT
QSvgFeComposite *ritual_ZN15QSvgFeCompositeC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectFS4_NS_8OperatorERK9QVector4D(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect,
    const QString *input2,
    QSvgFeComposite::Operator op,
    const QVector4D *k) {
  return new CuteQSvgFeComposite(
      parent,
      *input,
      *result,
      *rect,
      *input2,
      op,
      *k);
}

//  QSvgFeComposite::~QSvgFeComposite()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSvgFeCompositeD1Ev(QSvgFeComposite *self) {
  delete self;
}

//  Type QSvgFeComposite::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK15QSvgFeComposite4typeEv(
    const QSvgFeComposite *self) {
  return self->type();
}

//  QImage QSvgFeComposite::apply(const QMap<QString, QImage> &sources,
//      QPainter *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK15QSvgFeComposite5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeComposite *self,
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

//  bool QSvgFeComposite::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSvgFeComposite19requiresSourceAlphaEv(
    const QSvgFeComposite *self) {
  return self->requiresSourceAlpha();
}

//  QString QSvgFeComposite::input2() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSvgFeComposite6input2Ev(const QSvgFeComposite *self) {
  return new QString(self->input2());
}

//  Operator QSvgFeComposite::compositionOperator() const
extern "C" Q_DECL_EXPORT
QSvgFeComposite::Operator ritual_ZNK15QSvgFeComposite19compositionOperatorEv(
    const QSvgFeComposite *self) {
  return self->compositionOperator();
}

//  QVector4D QSvgFeComposite::k() const
extern "C" Q_DECL_EXPORT
QVector4D *ritual_ZNK15QSvgFeComposite1kEv(const QSvgFeComposite *self) {
  return new QVector4D(self->k());
}

//  a Python function taken by a CuteQSvgFeComposite, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeComposite(
    QSvgFeComposite *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeComposite *>(self)->take(key, call);
}

//  Type QSvgFeComposite::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK15QSvgFeComposite4typeEv(
    const QSvgFeComposite *self) {
  return self->QSvgFeComposite::type();
}

//  bool QSvgFeComposite::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK15QSvgFeComposite19requiresSourceAlphaEv(
    const QSvgFeComposite *self) {
  return self->QSvgFeComposite::requiresSourceAlpha();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QSvgFeComposite::m_input2
extern "C" Q_DECL_EXPORT
QString *ritual_get_15QSvgFeComposite8m_input2(QSvgFeComposite *self) {
  return new QString(self->m_input2);
}

//  writes the data member QString QSvgFeComposite::m_input2
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgFeComposite8m_input2(
    QSvgFeComposite *self,
    const QString *value) {
  self->m_input2 = *value;
}

//  reads the data member Operator QSvgFeComposite::m_operator
extern "C" Q_DECL_EXPORT
QSvgFeComposite::Operator ritual_get_15QSvgFeComposite10m_operator(
    QSvgFeComposite *self) {
  return self->m_operator;
}

//  writes the data member Operator QSvgFeComposite::m_operator
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgFeComposite10m_operator(
    QSvgFeComposite *self,
    QSvgFeComposite::Operator value) {
  self->m_operator = value;
}

//  reads the data member QVector4D QSvgFeComposite::m_k
extern "C" Q_DECL_EXPORT
QVector4D *ritual_get_15QSvgFeComposite3m_k(QSvgFeComposite *self) {
  return &self->m_k;
}

//  writes the data member QVector4D QSvgFeComposite::m_k
extern "C" Q_DECL_EXPORT
void ritual_set_15QSvgFeComposite3m_k(
    QSvgFeComposite *self,
    const QVector4D *value) {
  self->m_k = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QImage QSvgFeComposite::apply(const QMap<QString, QImage> &sources,
//      QPainter *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK15QSvgFeComposite5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeComposite *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->QSvgFeComposite::apply(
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

//  the QMetaType of QSvgFeComposite, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFeComposite() {
  return new QMetaType(QMetaType::fromType<QSvgFeComposite>());
}
