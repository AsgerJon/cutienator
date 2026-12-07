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

//  A QSvgFeBlend that Python can take functions over in. Every QSvgFeBlend
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef int (*CuteQSvgFeBlendCall0)(const void *, int *);
typedef const QImage * (*CuteQSvgFeBlendCall1)(const void *, const QMap<QString, QImage> *, QPainter *, const QRectF *, const QRectF *, int, int, int *);
typedef bool (*CuteQSvgFeBlendCall2)(const void *, int *);
typedef void (*CuteQSvgFeBlendCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeBlendCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall7)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeBlendCall8)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgFeBlendCall9)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgFeBlendCall10)(const void *, int *);
class CuteQSvgFeBlend : public QSvgFeBlend {
public:
  using QSvgFeBlend::QSvgFeBlend;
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

  //  Type QSvgFeBlend::type() const
  QSvgNode::Type type() const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQSvgFeBlendCall0 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall0>(taken[0]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QSvgNode::Type>(cuteGiven);
    }
    return QSvgFeBlend::type();
  }

  //  QImage QSvgFeBlend::apply(const QMap<QString, QImage> &sources,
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
      CuteQSvgFeBlendCall1 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall1>(taken[1]);
      const QImage * cuteGiven = cuteCall(this, &sources, p, &itemBounds, &filterBounds, static_cast<int>(primitiveUnits), static_cast<int>(filterUnits), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgFeBlend::apply(sources, p, itemBounds, filterBounds, primitiveUnits, filterUnits);
  }

  //  bool QSvgFeBlend::requiresSourceAlpha() const
  bool requiresSourceAlpha() const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQSvgFeBlendCall2 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgFeBlend::requiresSourceAlpha();
  }

  //  void QSvgFeFilterPrimitive::drawCommand(QPainter *a0, QSvgExtraStates
  //      &a1)
  void drawCommand(QPainter *a0, QSvgExtraStates &a1) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQSvgFeBlendCall3 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall3>(taken[3]);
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
      CuteQSvgFeBlendCall4 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall4>(taken[4]);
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
      CuteQSvgFeBlendCall5 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall5>(taken[5]);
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
      CuteQSvgFeBlendCall6 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall6>(taken[6]);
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
      CuteQSvgFeBlendCall7 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall7>(taken[7]);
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
      CuteQSvgFeBlendCall8 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall8>(taken[8]);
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
      CuteQSvgFeBlendCall9 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall9>(taken[9]);
      const QRectF * cuteGiven = cuteCall(this, p, &states, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQSvgFeBlendCall10 cuteCall = reinterpret_cast<CuteQSvgFeBlendCall10>(taken[10]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSvgNode::requiresGroupRendering();
  }
};

//  QSvgFeBlend::QSvgFeBlend(QSvgNode *parent, const QString &input, const
//      QString &result, const QSvgRectF &rect, const QString &input2, Mode
//      mode)
extern "C" Q_DECL_EXPORT
QSvgFeBlend *ritual_ZN11QSvgFeBlendC1EP8QSvgNodeRK7QStringS4_RK9QSvgRectFS4_NS_4ModeE(
    QSvgNode *parent,
    const QString *input,
    const QString *result,
    const QSvgRectF *rect,
    const QString *input2,
    QSvgFeBlend::Mode mode) {
  return new CuteQSvgFeBlend(parent, *input, *result, *rect, *input2, mode);
}

//  QSvgFeBlend::~QSvgFeBlend()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QSvgFeBlendD1Ev(QSvgFeBlend *self) {
  delete self;
}

//  Type QSvgFeBlend::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK11QSvgFeBlend4typeEv(const QSvgFeBlend *self) {
  return self->type();
}

//  QImage QSvgFeBlend::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK11QSvgFeBlend5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeBlend *self,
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

//  bool QSvgFeBlend::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QSvgFeBlend19requiresSourceAlphaEv(
    const QSvgFeBlend *self) {
  return self->requiresSourceAlpha();
}

//  QString QSvgFeBlend::input2() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QSvgFeBlend6input2Ev(const QSvgFeBlend *self) {
  return new QString(self->input2());
}

//  Mode QSvgFeBlend::mode() const
extern "C" Q_DECL_EXPORT
QSvgFeBlend::Mode ritual_ZNK11QSvgFeBlend4modeEv(const QSvgFeBlend *self) {
  return self->mode();
}

//  a Python function taken by a CuteQSvgFeBlend, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgFeBlend(
    QSvgFeBlend *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSvgFeBlend *>(self)->take(key, call);
}

//  Type QSvgFeBlend::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_own_ZNK11QSvgFeBlend4typeEv(const QSvgFeBlend *self) {
  return self->QSvgFeBlend::type();
}

//  bool QSvgFeBlend::requiresSourceAlpha() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK11QSvgFeBlend19requiresSourceAlphaEv(
    const QSvgFeBlend *self) {
  return self->QSvgFeBlend::requiresSourceAlpha();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString QSvgFeBlend::m_input2
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QSvgFeBlend8m_input2(QSvgFeBlend *self) {
  return new QString(self->m_input2);
}

//  writes the data member QString QSvgFeBlend::m_input2
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgFeBlend8m_input2(
    QSvgFeBlend *self,
    const QString *value) {
  self->m_input2 = *value;
}

//  reads the data member Mode QSvgFeBlend::m_mode
extern "C" Q_DECL_EXPORT
QSvgFeBlend::Mode ritual_get_11QSvgFeBlend6m_mode(QSvgFeBlend *self) {
  return self->m_mode;
}

//  writes the data member Mode QSvgFeBlend::m_mode
extern "C" Q_DECL_EXPORT
void ritual_set_11QSvgFeBlend6m_mode(
    QSvgFeBlend *self,
    QSvgFeBlend::Mode value) {
  self->m_mode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QImage QSvgFeBlend::apply(const QMap<QString, QImage> &sources, QPainter
//      *p, const QRectF &itemBounds, const QRectF &filterBounds,
//      QtSvg::UnitTypes primitiveUnits, QtSvg::UnitTypes filterUnits) const
extern "C" Q_DECL_EXPORT
QImage *ritual_own_ZNK11QSvgFeBlend5applyERK4QMapI7QString6QImageEP8QPainterRK6QRectFSA_N5QtSvg9UnitTypesESC_(
    const QSvgFeBlend *self,
    const QMap<QString, QImage> *sources,
    QPainter *p,
    const QRectF *itemBounds,
    const QRectF *filterBounds,
    QtSvg::UnitTypes primitiveUnits,
    QtSvg::UnitTypes filterUnits) {
  return new QImage(
      self->QSvgFeBlend::apply(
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

//  the QMetaType of QSvgFeBlend, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgFeBlend() {
  return new QMetaType(QMetaType::fromType<QSvgFeBlend>());
}
