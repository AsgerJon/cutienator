//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgfilter_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgfilter_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qimage.h>
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvghelper_p.h>
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <cstring>

//  A QSvgFeFilterPrimitive that Python can take functions over in. Every QSvgFeFilterPrimitive
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteQSvgFeFilterPrimitiveCall0)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFilterPrimitiveCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeFilterPrimitiveCall2)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeFilterPrimitiveCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QImage * (*CuteQSvgFeFilterPrimitiveCall4)(const void *, const QMap<QString, QImage> *, QPainter *, const QRectF *, const QRectF *, int, int, int *);
typedef bool (*CuteQSvgFeFilterPrimitiveCall5)(const void *, int *);
typedef const QRectF * (*CuteQSvgFeFilterPrimitiveCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFilterPrimitiveCall7)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef int (*CuteQSvgFeFilterPrimitiveCall8)(const void *, int *);
typedef const QRectF * (*CuteQSvgFeFilterPrimitiveCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeFilterPrimitiveCall10)(const void *, int *);
class CuteQSvgFeFilterPrimitive : public QSvgFeFilterPrimitive {
public:
  using QSvgFeFilterPrimitive::QSvgFeFilterPrimitive;
  void *taken[11] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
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

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall0 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall0>(taken[0]);
      cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return;
    }
    QSvgFeFilterPrimitive::drawCommand(a0, a1);
  }

  //  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0,
  //      QSvgExtraStates &a1) const
  bool shouldDrawNode(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall1 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall1>(taken[1]);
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
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall2 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall2>(taken[2]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalFastBounds(a0, a1);
  }

  //  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
  //      QSvgExtraStates &a1) const
  QRectF internalBounds(QPainter *a0, QSvgExtraStates &a1) const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall3 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall3>(taken[3]);
      const QRectF * cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeFilterPrimitive::internalBounds(a0, a1);
  }

  //  QImage QSvgFeFilterPrimitive::apply(const QMap<QString, QImage>
  //      &sources, QPainter *p, const QRectF &itemBounds, const QRectF
  //      &filterBounds, QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes
  //      filterUnits) const
  QImage apply(
      const QMap<QString, QImage> &sources,
      QPainter *p,
      const QRectF &itemBounds,
      const QRectF &filterBounds,
      QtSvg::UnitTypes primitiveUnits,
      QtSvg::UnitTypes filterUnits) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall4 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall4>(taken[4]);
      const QImage * cuteGiven = cuteCall(this, &sources, p, &itemBounds, &filterBounds, static_cast<int>(primitiveUnits), static_cast<int>(filterUnits), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QImage();
  }

  //  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall5 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall5>(taken[5]);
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
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall6 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall6>(taken[6]);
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
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall7 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, a0, &a1, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  Type QSvgNode::type() const
  QSvgNode::Type type() const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall8 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall8>(taken[8]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSvgNode::Type>(cuteGiven);
    }
    return QSvgNode::Type();
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall9 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSvgFeFilterPrimitiveCall10 cuteCall = reinterpret_cast<CuteQSvgFeFilterPrimitiveCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeFilterPrimitive::~QSvgFeFilterPrimitive()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSvgFeFilterPrimitiveD1Ev(QSvgFeFilterPrimitive *self) {
  delete self;
}

//  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSvgFeFilterPrimitive11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->drawCommand(a0, *a1);
}

//  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0, QSvgExtraStates
//      &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QSvgFeFilterPrimitive14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->shouldDrawNode(a0, *a1);
}

//  QRectF QSvgFeFilterPrimitive::internalFastBounds(QPainter *a0,
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QSvgFeFilterPrimitive18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return new QRectF(self->internalFastBounds(a0, *a1));
}

//  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QSvgFeFilterPrimitive14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return new QRectF(self->internalBounds(a0, *a1));
}

//  QRectF QSvgFeFilterPrimitive::localSubRegion(const QRectF &itemBounds,
//      const QRectF &filterBounds, QtSvg::UnitTypes primitiveUnits,
//      QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QSvgFeFilterPrimitive14localSubRegionERK6QRectFS2_N5QtSvg9UnitTypesES4_(
    const QSvgFeFilterPrimitive *self,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QRectF(
      self->localSubRegion(
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  QRectF QSvgFeFilterPrimitive::globalSubRegion(QPainter *p, const QRectF
//      &itemBounds, const QRectF &filterBounds, QtSvg::UnitTypes
//      primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK21QSvgFeFilterPrimitive15globalSubRegionEP8QPainterRK6QRectFS4_N5QtSvg9UnitTypesES6_(
    const QSvgFeFilterPrimitive *self,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QRectF(
      self->globalSubRegion(
          p,
          *itemBounds,
          *filterBounds,
          primitiveUnits,
          filterUnits));
}

//  void QSvgFeFilterPrimitive::clipToTransformedBounds(QImage *buffer,
//      QPainter *p, const QRectF &localRect) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK21QSvgFeFilterPrimitive23clipToTransformedBoundsEP6QImageP8QPainterRK6QRectF(
    const QSvgFeFilterPrimitive *self,
    QImage *buffer,
    QPainter *p,
    const QRectF *localRect) {
  self->clipToTransformedBounds(buffer, p, *localRect);
}

//  QImage QSvgFeFilterPrimitive::apply(const QMap<QString, QImage> &sources,
//      QPainter *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK21QSvgFeFilterPrimitive5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeFilterPrimitive *self,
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

//  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv(
    const QSvgFeFilterPrimitive *self) {
  return self->requiresSourceAlpha();
}

//  QString QSvgFeFilterPrimitive::input() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QSvgFeFilterPrimitive5inputEv(
    const QSvgFeFilterPrimitive *self) {
  return new QString(self->input());
}

//  QString QSvgFeFilterPrimitive::result() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK21QSvgFeFilterPrimitive6resultEv(
    const QSvgFeFilterPrimitive *self) {
  return new QString(self->result());
}

//  QSvgRectF QSvgFeFilterPrimitive::rect() const
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_ZNK21QSvgFeFilterPrimitive4rectEv(
    const QSvgFeFilterPrimitive *self) {
  return new QSvgRectF(self->rect());
}

//  const QSvgFeFilterPrimitive
//      *QSvgFeFilterPrimitive::castToFilterPrimitive(const QSvgNode *node)
extern "C" Q_DECL_EXPORT
const QSvgFeFilterPrimitive *ritual_ZN21QSvgFeFilterPrimitive21castToFilterPrimitiveEPK8QSvgNode(
    const QSvgNode *node) {
  return QSvgFeFilterPrimitive::castToFilterPrimitive(node);
}

//  a Python function taken by a CuteQSvgFeFilterPrimitive, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeFilterPrimitive(
    QSvgFeFilterPrimitive *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeFilterPrimitive *>(self)->take(key, call);
}

//  bool QSvgFeFilterPrimitive::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QSvgFeFilterPrimitive19requiresSourceAlphaEv(
    const QSvgFeFilterPrimitive *self) {
  return self->QSvgFeFilterPrimitive::requiresSourceAlpha();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QSvgFeFilterPrimitive::m_input
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QSvgFeFilterPrimitive7m_input(
    QSvgFeFilterPrimitive *self) {
  return new QString(self->m_input);
}

//  writes the data member QString QSvgFeFilterPrimitive::m_input
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgFeFilterPrimitive7m_input(
    QSvgFeFilterPrimitive *self,
    const QString *value) {
  self->m_input = *value;
}

//  reads the data member QString QSvgFeFilterPrimitive::m_result
extern "C" Q_DECL_EXPORT
QString *ritual_get_21QSvgFeFilterPrimitive8m_result(
    QSvgFeFilterPrimitive *self) {
  return new QString(self->m_result);
}

//  writes the data member QString QSvgFeFilterPrimitive::m_result
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgFeFilterPrimitive8m_result(
    QSvgFeFilterPrimitive *self,
    const QString *value) {
  self->m_result = *value;
}

//  reads the data member QSvgRectF QSvgFeFilterPrimitive::m_rect
extern "C" Q_DECL_EXPORT
QSvgRectF *ritual_get_21QSvgFeFilterPrimitive6m_rect(
    QSvgFeFilterPrimitive *self) {
  return &self->m_rect;
}

//  writes the data member QSvgRectF QSvgFeFilterPrimitive::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_21QSvgFeFilterPrimitive6m_rect(
    QSvgFeFilterPrimitive *self,
    const QSvgRectF *value) {
  self->m_rect = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
//      &a1)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN21QSvgFeFilterPrimitive11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  self->QSvgFeFilterPrimitive::drawCommand(a0, *a1);
}

//  bool QSvgFeFilterPrimitive::shouldDrawNode(QPainter *a0, QSvgExtraStates
//      &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK21QSvgFeFilterPrimitive14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return self->QSvgFeFilterPrimitive::shouldDrawNode(a0, *a1);
}

//  QRectF QSvgFeFilterPrimitive::internalFastBounds(QPainter *a0,
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK21QSvgFeFilterPrimitive18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return new QRectF(
      self->QSvgFeFilterPrimitive::internalFastBounds(
          a0,
          *a1));
}

//  QRectF QSvgFeFilterPrimitive::internalBounds(QPainter *a0,
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK21QSvgFeFilterPrimitive14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgFeFilterPrimitive *self,
    QPainter *a0,
    QSvgExtraStates *a1) {
  return new QRectF(self->QSvgFeFilterPrimitive::internalBounds(a0, *a1));
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSvgFeFilterPrimitive::QSvgFeFilterPrimitive(QSvgNode *parent, const
//      QString &input, const QString &result, const QSvgRectF &rect)
extern "C" Q_DECL_EXPORT
QSvgFeFilterPrimitive *ritual_ZN21QSvgFeFilterPrimitiveC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectF(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect) {
  return new CuteQSvgFeFilterPrimitive(parent, *input, *result, *rect);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgFeFilterPrimitive, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFeFilterPrimitive() {
  return new QMetaType(QMetaType::fromType<QSvgFeFilterPrimitive>());
}
