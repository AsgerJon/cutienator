//  Written by dev_tooling.RitualGenerator from the records of
//  QtSvg/6.12.0/QtSvg/private/qsvgnode_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtSvg/private/qtsvgglobal_p.h>
#include <QtSvg/QtSvg>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSvg/private/qsvgnode_p.h>
#include <QtSvg/private/qsvgstyle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <QtGui/qimage.h>
#include <QtCore/qlatin1stringview.h>
#include <QtCore/qstring.h>
#include <QtGui/qpainterpath.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QSvgNode that Python can take functions over in. Every QSvgNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSvgNodeCall0)(const void *, const QPainter *, const QSvgExtraStates *, int *);
typedef void (*CuteQSvgNodeCall1)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef int (*CuteQSvgNodeCall2)(const void *, int *);
typedef const QRectF * (*CuteQSvgNodeCall3)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgNodeCall4)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgNodeCall5)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef const QRectF * (*CuteQSvgNodeCall6)(const void *, QPainter *, QSvgExtraStates *, int *);
typedef bool (*CuteQSvgNodeCall7)(const void *, int *);
typedef bool (*CuteQSvgNodeCall8)(const void *, QPainter *, QSvgExtraStates *, int *);
class CuteQSvgNode : public QSvgNode {
public:
  using QSvgNode::QSvgNode;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode4typeEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode22requiresGroupRenderingEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  bool QSvgNode::separateFillStroke(const QPainter *a0, const
  //      QSvgExtraStates &a1) const
  bool separateFillStroke(
      const QPainter *a0,
      const QSvgExtraStates &a1) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSvgNodeCall0 call = reinterpret_cast<CuteQSvgNodeCall0>(taken[0]);
      bool given = call(this, a0, &a1, &handled);
      if (handled) return given;
    }
    return QSvgNode::separateFillStroke(a0, a1);
  }

  //  void QSvgNode::drawCommand(QPainter *p, QSvgExtraStates &states)
  void drawCommand(QPainter *p, QSvgExtraStates &states) override {
    if (taken[1]) {
      int handled = 0;
      CuteQSvgNodeCall1 call = reinterpret_cast<CuteQSvgNodeCall1>(taken[1]);
      call(this, p, &states, &handled);
      if (handled) return;
    }
  }

  //  Type QSvgNode::type() const
  QSvgNode::Type type() const override {
    if (taken[2]) {
      int handled = 0;
      CuteQSvgNodeCall2 call = reinterpret_cast<CuteQSvgNodeCall2>(taken[2]);
      int given = call(this, &handled);
      if (handled) return static_cast<QSvgNode::Type>(given);
    }
    return QSvgNode::Type();
  }

  //  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF internalFastBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[3]) {
      int handled = 0;
      CuteQSvgNodeCall3 call = reinterpret_cast<CuteQSvgNodeCall3>(taken[3]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalFastBounds(p, states);
  }

  //  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
  //      const
  QRectF internalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[4]) {
      int handled = 0;
      CuteQSvgNodeCall4 call = reinterpret_cast<CuteQSvgNodeCall4>(taken[4]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::internalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedInternalBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[5]) {
      int handled = 0;
      CuteQSvgNodeCall5 call = reinterpret_cast<CuteQSvgNodeCall5>(taken[5]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedInternalBounds(p, states);
  }

  //  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates
  //      &states) const
  QRectF decoratedBounds(
      QPainter *p,
      QSvgExtraStates &states) const override {
    if (taken[6]) {
      int handled = 0;
      CuteQSvgNodeCall6 call = reinterpret_cast<CuteQSvgNodeCall6>(taken[6]);
      const QRectF * given = call(this, p, &states, &handled);
      if (handled && given) return *given;
    }
    return QSvgNode::decoratedBounds(p, states);
  }

  //  bool QSvgNode::requiresGroupRendering() const
  bool requiresGroupRendering() const override {
    if (taken[7]) {
      int handled = 0;
      CuteQSvgNodeCall7 call = reinterpret_cast<CuteQSvgNodeCall7>(taken[7]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSvgNode::requiresGroupRendering();
  }

  //  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states)
  //      const
  bool shouldDrawNode(QPainter *p, QSvgExtraStates &states) const override {
    if (taken[8]) {
      int handled = 0;
      CuteQSvgNodeCall8 call = reinterpret_cast<CuteQSvgNodeCall8>(taken[8]);
      bool given = call(this, p, &states, &handled);
      if (handled) return given;
    }
    return QSvgNode::shouldDrawNode(p, states);
  }
};

//  QSvgNode::~QSvgNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNodeD1Ev(QSvgNode *self) {
  delete self;
}

//  void QSvgNode::draw(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode4drawEP8QPainterR15QSvgExtraStates(
    QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->draw(p, *states);
}

//  bool QSvgNode::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgNode *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->separateFillStroke(a0, *a1);
}

//  void QSvgNode::drawCommand(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode11drawCommandEP8QPainterR15QSvgExtraStates(
    QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->drawCommand(p, *states);
}

//  void QSvgNode::fillThenStroke(QPainter *p, QSvgExtraStates &states)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode14fillThenStrokeEP8QPainterR15QSvgExtraStates(
    QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->fillThenStroke(p, *states);
}

//  QImage QSvgNode::drawIntoBuffer(QPainter *p, QSvgExtraStates &states,
//      const QRect &boundsRect)
extern "C" Q_DECL_EXPORT
QImage *ritual_ZN8QSvgNode14drawIntoBufferEP8QPainterR15QSvgExtraStatesRK5QRect(
    QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states,
    const QRect *boundsRect) {
  return new QImage(self->drawIntoBuffer(p, *states, *boundsRect));
}

//  void QSvgNode::applyMaskToBuffer(QImage *proxy, const QImage &mask) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode17applyMaskToBufferEP6QImageRKS0_(
    const QSvgNode *self,
    QImage *proxy,
    const QImage *mask) {
  self->applyMaskToBuffer(proxy, *mask);
}

//  void QSvgNode::drawWithMask(QPainter *p, QSvgExtraStates &states, const
//      QImage &mask, const QRect &boundsRect)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode12drawWithMaskEP8QPainterR15QSvgExtraStatesRK6QImageRK5QRect(
    QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states,
    const QImage *mask,
    const QRect *boundsRect) {
  self->drawWithMask(p, *states, *mask, *boundsRect);
}

//  void QSvgNode::applyBufferToCanvas(QPainter *p, const QImage &proxy)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode19applyBufferToCanvasEP8QPainterRK6QImage(
    const QSvgNode *self,
    QPainter *p,
    const QImage *proxy) {
  self->applyBufferToCanvas(p, *proxy);
}

//  QSvgNode *QSvgNode::parent() const
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_ZNK8QSvgNode6parentEv(const QSvgNode *self) {
  return self->parent();
}

//  bool QSvgNode::isDescendantOf(const QSvgNode *parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode14isDescendantOfEPKS_(
    const QSvgNode *self,
    const QSvgNode *parent) {
  return self->isDescendantOf(parent);
}

//  void QSvgNode::applyStyle(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode10applyStyleEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->applyStyle(p, *states);
}

//  void QSvgNode::applyStyleRecursive(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode19applyStyleRecursiveEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->applyStyleRecursive(p, *states);
}

//  void QSvgNode::revertStyle(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode11revertStyleEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revertStyle(p, *states);
}

//  void QSvgNode::revertStyleRecursive(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode20revertStyleRecursiveEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revertStyleRecursive(p, *states);
}

//  void QSvgNode::applyAnimatedStyle(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode18applyAnimatedStyleEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->applyAnimatedStyle(p, *states);
}

//  void QSvgNode::revertAnimatedStyle(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK8QSvgNode19revertAnimatedStyleEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  self->revertAnimatedStyle(p, *states);
}

//  QSvgStyleProperty *QSvgNode::styleProperty(QSvgStyleProperty::Type type)
//      const
extern "C" Q_DECL_EXPORT
QSvgStyleProperty *ritual_ZNK8QSvgNode13stylePropertyEN17QSvgStyleProperty4TypeE(
    const QSvgNode *self,
    QSvgStyleProperty::Type type) {
  return self->styleProperty(type);
}

//  QSvgDocument *QSvgNode::document() const
extern "C" Q_DECL_EXPORT
QSvgDocument *ritual_ZNK8QSvgNode8documentEv(const QSvgNode *self) {
  return self->document();
}

//  Type QSvgNode::type() const
extern "C" Q_DECL_EXPORT
QSvgNode::Type ritual_ZNK8QSvgNode4typeEv(const QSvgNode *self) {
  return self->type();
}

//  QLatin1StringView QSvgNode::typeName() const
extern "C" Q_DECL_EXPORT
QLatin1String *ritual_ZNK8QSvgNode8typeNameEv(const QSvgNode *self) {
  return new QLatin1String(self->typeName());
}

//  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalFastBounds(p, *states));
}

//  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->internalBounds(p, *states));
}

//  QRectF QSvgNode::bounds(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode6boundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->bounds(p, *states));
}

//  QRectF QSvgNode::bounds(const QSvgDocument *doc) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode6boundsEPK12QSvgDocument(
    const QSvgNode *self,
    const QSvgDocument *doc) {
  return new QRectF(self->bounds(doc));
}

//  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedInternalBounds(p, *states));
}

//  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->decoratedBounds(p, *states));
}

//  void QSvgNode::setRequiredFeatures(const QStringList &lst)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode19setRequiredFeaturesERK5QListI7QStringE(
    QSvgNode *self,
    const QList<QString> *lst) {
  self->setRequiredFeatures(*lst);
}

//  const QStringList &QSvgNode::requiredFeatures() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QSvgNode16requiredFeaturesEv(
    const QSvgNode *self) {
  return new QList<QString>(self->requiredFeatures());
}

//  void QSvgNode::setRequiredExtensions(const QStringList &lst)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode21setRequiredExtensionsERK5QListI7QStringE(
    QSvgNode *self,
    const QList<QString> *lst) {
  self->setRequiredExtensions(*lst);
}

//  const QStringList &QSvgNode::requiredExtensions() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QSvgNode18requiredExtensionsEv(
    const QSvgNode *self) {
  return new QList<QString>(self->requiredExtensions());
}

//  void QSvgNode::setRequiredLanguages(const QStringList &lst)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode20setRequiredLanguagesERK5QListI7QStringE(
    QSvgNode *self,
    const QList<QString> *lst) {
  self->setRequiredLanguages(*lst);
}

//  const QStringList &QSvgNode::requiredLanguages() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QSvgNode17requiredLanguagesEv(
    const QSvgNode *self) {
  return new QList<QString>(self->requiredLanguages());
}

//  void QSvgNode::setRequiredFormats(const QStringList &lst)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode18setRequiredFormatsERK5QListI7QStringE(
    QSvgNode *self,
    const QList<QString> *lst) {
  self->setRequiredFormats(*lst);
}

//  const QStringList &QSvgNode::requiredFormats() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QSvgNode15requiredFormatsEv(
    const QSvgNode *self) {
  return new QList<QString>(self->requiredFormats());
}

//  void QSvgNode::setRequiredFonts(const QStringList &lst)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode16setRequiredFontsERK5QListI7QStringE(
    QSvgNode *self,
    const QList<QString> *lst) {
  self->setRequiredFonts(*lst);
}

//  const QStringList &QSvgNode::requiredFonts() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK8QSvgNode13requiredFontsEv(const QSvgNode *self) {
  return new QList<QString>(self->requiredFonts());
}

//  void QSvgNode::setVisible(bool visible)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode10setVisibleEb(QSvgNode *self, bool visible) {
  self->setVisible(visible);
}

//  bool QSvgNode::isVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode9isVisibleEv(const QSvgNode *self) {
  return self->isVisible();
}

//  void QSvgNode::setDisplayMode(DisplayMode display)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode14setDisplayModeENS_11DisplayModeE(
    QSvgNode *self,
    QSvgNode::DisplayMode display) {
  self->setDisplayMode(display);
}

//  DisplayMode QSvgNode::displayMode() const
extern "C" Q_DECL_EXPORT
QSvgNode::DisplayMode ritual_ZNK8QSvgNode11displayModeEv(
    const QSvgNode *self) {
  return self->displayMode();
}

//  QString QSvgNode::nodeId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode6nodeIdEv(const QSvgNode *self) {
  return new QString(self->nodeId());
}

//  void QSvgNode::setNodeId(const QString &i)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode9setNodeIdERK7QString(
    QSvgNode *self,
    const QString *i) {
  self->setNodeId(*i);
}

//  QString QSvgNode::xmlClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode8xmlClassEv(const QSvgNode *self) {
  return new QString(self->xmlClass());
}

//  void QSvgNode::setXmlClass(const QString &str)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode11setXmlClassERK7QString(
    QSvgNode *self,
    const QString *str) {
  self->setXmlClass(*str);
}

//  QString QSvgNode::maskId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode6maskIdEv(const QSvgNode *self) {
  return new QString(self->maskId());
}

//  void QSvgNode::setMaskId(const QString &str)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode9setMaskIdERK7QString(
    QSvgNode *self,
    const QString *str) {
  self->setMaskId(*str);
}

//  bool QSvgNode::hasMask() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode7hasMaskEv(const QSvgNode *self) {
  return self->hasMask();
}

//  QString QSvgNode::filterId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode8filterIdEv(const QSvgNode *self) {
  return new QString(self->filterId());
}

//  void QSvgNode::setFilterId(const QString &str)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode11setFilterIdERK7QString(
    QSvgNode *self,
    const QString *str) {
  self->setFilterId(*str);
}

//  bool QSvgNode::hasFilter() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode9hasFilterEv(const QSvgNode *self) {
  return self->hasFilter();
}

//  QString QSvgNode::markerStartId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode13markerStartIdEv(const QSvgNode *self) {
  return new QString(self->markerStartId());
}

//  void QSvgNode::setMarkerStartId(const QString &str)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode16setMarkerStartIdERK7QString(
    QSvgNode *self,
    const QString *str) {
  self->setMarkerStartId(*str);
}

//  bool QSvgNode::hasMarkerStart() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode14hasMarkerStartEv(const QSvgNode *self) {
  return self->hasMarkerStart();
}

//  QString QSvgNode::markerMidId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode11markerMidIdEv(const QSvgNode *self) {
  return new QString(self->markerMidId());
}

//  void QSvgNode::setMarkerMidId(const QString &str)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode14setMarkerMidIdERK7QString(
    QSvgNode *self,
    const QString *str) {
  self->setMarkerMidId(*str);
}

//  bool QSvgNode::hasMarkerMid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode12hasMarkerMidEv(const QSvgNode *self) {
  return self->hasMarkerMid();
}

//  QString QSvgNode::markerEndId() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK8QSvgNode11markerEndIdEv(const QSvgNode *self) {
  return new QString(self->markerEndId());
}

//  void QSvgNode::setMarkerEndId(const QString &str)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode14setMarkerEndIdERK7QString(
    QSvgNode *self,
    const QString *str) {
  self->setMarkerEndId(*str);
}

//  bool QSvgNode::hasMarkerEnd() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode12hasMarkerEndEv(const QSvgNode *self) {
  return self->hasMarkerEnd();
}

//  bool QSvgNode::hasAnyMarker() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode12hasAnyMarkerEv(const QSvgNode *self) {
  return self->hasAnyMarker();
}

//  bool QSvgNode::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode22requiresGroupRenderingEv(const QSvgNode *self) {
  return self->requiresGroupRendering();
}

//  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->shouldDrawNode(p, *states);
}

//  const QSvgStaticStyle &QSvgNode::style() const
extern "C" Q_DECL_EXPORT
const QSvgStaticStyle *ritual_ZNK8QSvgNode5styleEv(const QSvgNode *self) {
  return &(self->style());
}

//  QRectF QSvgNode::filterRegion(const QSvgDocument *doc, QRectF bounds)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZNK8QSvgNode12filterRegionEPK12QSvgDocument6QRectF(
    const QSvgNode *self,
    const QSvgDocument *doc,
    const QRectF *bounds) {
  return new QRectF(self->filterRegion(doc, *bounds));
}

//  qreal QSvgNode::strokeWidth(QPainter *p)
extern "C" Q_DECL_EXPORT
qreal ritual_ZN8QSvgNode11strokeWidthEP8QPainter(QPainter *p) {
  return QSvgNode::strokeWidth(p);
}

//  void QSvgNode::initPainter(QPainter *p)
extern "C" Q_DECL_EXPORT
void ritual_ZN8QSvgNode11initPainterEP8QPainter(QPainter *p) {
  QSvgNode::initPainter(p);
}

//  QRectF QSvgNode::boundsOnStroke(QPainter *p, const QPainterPath &path,
//      qreal width, BoundsMode mode)
extern "C" Q_DECL_EXPORT
QRectF *ritual_ZN8QSvgNode14boundsOnStrokeEP8QPainterRK12QPainterPathdNS_10BoundsModeE(
    QPainter *p,
    const QPainterPath *path,
    qreal width,
    QSvgNode::BoundsMode mode) {
  return new QRectF(QSvgNode::boundsOnStroke(p, *path, width, mode));
}

//  a Python function taken by a CuteQSvgNode, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSvgNode(QSvgNode *self, const char *key, void *call) {
  return static_cast<CuteQSvgNode *>(self)->take(key, call);
}

//  bool QSvgNode::separateFillStroke(const QPainter *a0, const
//      QSvgExtraStates &a1) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgNode18separateFillStrokeEPK8QPainterRK15QSvgExtraStates(
    const QSvgNode *self,
    const QPainter *a0,
    const QSvgExtraStates *a1) {
  return self->QSvgNode::separateFillStroke(a0, *a1);
}

//  bool QSvgNode::requiresGroupRendering() const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgNode22requiresGroupRenderingEv(
    const QSvgNode *self) {
  return self->QSvgNode::requiresGroupRendering();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSvgAnimatedStyle QSvgNode::m_animatedStyle
extern "C" Q_DECL_EXPORT
QSvgAnimatedStyle *ritual_get_8QSvgNode15m_animatedStyle(QSvgNode *self) {
  return &self->m_animatedStyle;
}

//  writes the data member QSvgAnimatedStyle QSvgNode::m_animatedStyle
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode15m_animatedStyle(
    QSvgNode *self,
    const QSvgAnimatedStyle *value) {
  self->m_animatedStyle = *value;
}

//  reads the data member QSvgNode * QSvgNode::m_parent
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_get_8QSvgNode8m_parent(QSvgNode *self) {
  return self->m_parent;
}

//  writes the data member QSvgNode * QSvgNode::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode8m_parent(QSvgNode *self, QSvgNode *value) {
  self->m_parent = value;
}

//  reads the data member QStringList QSvgNode::m_requiredFeatures
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8QSvgNode18m_requiredFeatures(QSvgNode *self) {
  return &self->m_requiredFeatures;
}

//  writes the data member QStringList QSvgNode::m_requiredFeatures
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode18m_requiredFeatures(
    QSvgNode *self,
    const QList<QString> *value) {
  self->m_requiredFeatures = *value;
}

//  reads the data member QStringList QSvgNode::m_requiredExtensions
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8QSvgNode20m_requiredExtensions(QSvgNode *self) {
  return &self->m_requiredExtensions;
}

//  writes the data member QStringList QSvgNode::m_requiredExtensions
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode20m_requiredExtensions(
    QSvgNode *self,
    const QList<QString> *value) {
  self->m_requiredExtensions = *value;
}

//  reads the data member QStringList QSvgNode::m_requiredLanguages
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8QSvgNode19m_requiredLanguages(QSvgNode *self) {
  return &self->m_requiredLanguages;
}

//  writes the data member QStringList QSvgNode::m_requiredLanguages
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode19m_requiredLanguages(
    QSvgNode *self,
    const QList<QString> *value) {
  self->m_requiredLanguages = *value;
}

//  reads the data member QStringList QSvgNode::m_requiredFormats
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8QSvgNode17m_requiredFormats(QSvgNode *self) {
  return &self->m_requiredFormats;
}

//  writes the data member QStringList QSvgNode::m_requiredFormats
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode17m_requiredFormats(
    QSvgNode *self,
    const QList<QString> *value) {
  self->m_requiredFormats = *value;
}

//  reads the data member QStringList QSvgNode::m_requiredFonts
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_8QSvgNode15m_requiredFonts(QSvgNode *self) {
  return &self->m_requiredFonts;
}

//  writes the data member QStringList QSvgNode::m_requiredFonts
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode15m_requiredFonts(
    QSvgNode *self,
    const QList<QString> *value) {
  self->m_requiredFonts = *value;
}

//  reads the data member QString QSvgNode::m_id
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode4m_id(QSvgNode *self) {
  return new QString(self->m_id);
}

//  writes the data member QString QSvgNode::m_id
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode4m_id(QSvgNode *self, const QString *value) {
  self->m_id = *value;
}

//  reads the data member QString QSvgNode::m_class
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode7m_class(QSvgNode *self) {
  return new QString(self->m_class);
}

//  writes the data member QString QSvgNode::m_class
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode7m_class(QSvgNode *self, const QString *value) {
  self->m_class = *value;
}

//  reads the data member QString QSvgNode::m_maskId
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode8m_maskId(QSvgNode *self) {
  return new QString(self->m_maskId);
}

//  writes the data member QString QSvgNode::m_maskId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode8m_maskId(QSvgNode *self, const QString *value) {
  self->m_maskId = *value;
}

//  reads the data member QString QSvgNode::m_filterId
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode10m_filterId(QSvgNode *self) {
  return new QString(self->m_filterId);
}

//  writes the data member QString QSvgNode::m_filterId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode10m_filterId(QSvgNode *self, const QString *value) {
  self->m_filterId = *value;
}

//  reads the data member QString QSvgNode::m_markerStartId
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode15m_markerStartId(QSvgNode *self) {
  return new QString(self->m_markerStartId);
}

//  writes the data member QString QSvgNode::m_markerStartId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode15m_markerStartId(
    QSvgNode *self,
    const QString *value) {
  self->m_markerStartId = *value;
}

//  reads the data member QString QSvgNode::m_markerMidId
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode13m_markerMidId(QSvgNode *self) {
  return new QString(self->m_markerMidId);
}

//  writes the data member QString QSvgNode::m_markerMidId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode13m_markerMidId(
    QSvgNode *self,
    const QString *value) {
  self->m_markerMidId = *value;
}

//  reads the data member QString QSvgNode::m_markerEndId
extern "C" Q_DECL_EXPORT
QString *ritual_get_8QSvgNode13m_markerEndId(QSvgNode *self) {
  return new QString(self->m_markerEndId);
}

//  writes the data member QString QSvgNode::m_markerEndId
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode13m_markerEndId(
    QSvgNode *self,
    const QString *value) {
  self->m_markerEndId = *value;
}

//  reads the data member QRectF QSvgNode::m_cachedBounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_8QSvgNode14m_cachedBounds(QSvgNode *self) {
  return &self->m_cachedBounds;
}

//  writes the data member QRectF QSvgNode::m_cachedBounds
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode14m_cachedBounds(
    QSvgNode *self,
    const QRectF *value) {
  self->m_cachedBounds = *value;
}

//  reads the data member DisplayMode QSvgNode::m_displayMode
extern "C" Q_DECL_EXPORT
QSvgNode::DisplayMode ritual_get_8QSvgNode13m_displayMode(QSvgNode *self) {
  return self->m_displayMode;
}

//  writes the data member DisplayMode QSvgNode::m_displayMode
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode13m_displayMode(
    QSvgNode *self,
    QSvgNode::DisplayMode value) {
  self->m_displayMode = value;
}

//  reads the data member bool QSvgNode::m_visible
extern "C" Q_DECL_EXPORT
bool ritual_get_8QSvgNode9m_visible(QSvgNode *self) {
  return self->m_visible;
}

//  writes the data member bool QSvgNode::m_visible
extern "C" Q_DECL_EXPORT
void ritual_set_8QSvgNode9m_visible(QSvgNode *self, bool value) {
  self->m_visible = value;
}

//  QList<QSvgNode *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSvgNode *> *ritual_list_make_QSvgNode_ptr() {
  return new QList<QSvgNode *>();
}

//  void QList<QSvgNode *>::append(const QSvgNode * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSvgNode_ptr(
    QList<QSvgNode *> *self,
    QSvgNode *element) {
  self->append(element);
}

//  qsizetype QList<QSvgNode *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSvgNode_ptr(const QList<QSvgNode *> *self) {
  return self->size();
}

//  const QSvgNode * &QList<QSvgNode *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_list_at_QSvgNode_ptr(
    const QList<QSvgNode *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSvgNode *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSvgNode_ptr(QList<QSvgNode *> *self) {
  delete self;
}

//  Added by hand on 2026-11-30: the rituals of QHash<QString, QSvgNode *>,
//  which the cute class calls; written as the generator writes those of
//  other maps.
#include <QtCore/qhash.h>
#include <iterator>

//  QHash<QString, QSvgNode *>: QHash<QString, QSvgNode *>()
extern "C" Q_DECL_EXPORT
QHash<QString, QSvgNode *> *ritual_map_make_QHash_QString_QSvgNode_ptr() {
  return new QHash<QString, QSvgNode *>();
}

//  QHash<QString, QSvgNode *>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QSvgNode_ptr(
    QHash<QString, QSvgNode *> *self,
    const QString *key,
    QSvgNode *value) {
  self->insert(*key, value);
}

//  QHash<QString, QSvgNode *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QSvgNode_ptr(
    const QHash<QString, QSvgNode *> *self) {
  return self->size();
}

//  QHash<QString, QSvgNode *>: the key at a place
extern "C" Q_DECL_EXPORT
QString * ritual_map_key_QHash_QString_QSvgNode_ptr(
    const QHash<QString, QSvgNode *> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QSvgNode *>: the value at a place
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_map_value_QHash_QString_QSvgNode_ptr(
    const QHash<QString, QSvgNode *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QString, QSvgNode *>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QSvgNode_ptr(
    const QHash<QString, QSvgNode *> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QSvgNode *>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QSvgNode *ritual_map_get_QHash_QString_QSvgNode_ptr(
    const QHash<QString, QSvgNode *> *self,
    const QString *key) {
  return self->value(*key);
}

//  QHash<QString, QSvgNode *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QSvgNode_ptr(QHash<QString, QSvgNode *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QRectF QSvgNode::internalFastBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgNode18internalFastBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgNode::internalFastBounds(p, *states));
}

//  QRectF QSvgNode::internalBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgNode14internalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgNode::internalBounds(p, *states));
}

//  QRectF QSvgNode::decoratedInternalBounds(QPainter *p, QSvgExtraStates
//      &states) const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgNode23decoratedInternalBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgNode::decoratedInternalBounds(p, *states));
}

//  QRectF QSvgNode::decoratedBounds(QPainter *p, QSvgExtraStates &states)
//      const
extern "C" Q_DECL_EXPORT
QRectF *ritual_own_ZNK8QSvgNode15decoratedBoundsEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return new QRectF(self->QSvgNode::decoratedBounds(p, *states));
}

//  bool QSvgNode::shouldDrawNode(QPainter *p, QSvgExtraStates &states) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK8QSvgNode14shouldDrawNodeEP8QPainterR15QSvgExtraStates(
    const QSvgNode *self,
    QPainter *p,
    QSvgExtraStates *states) {
  return self->QSvgNode::shouldDrawNode(p, *states);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSvgNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSvgNode() {
  return new QMetaType(QMetaType::fromType<QSvgNode>());
}

//  the QMetaType of QList<QSvgNode *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSvgNode_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSvgNode *>>());
}

//  the QMetaSequence of QList<QSvgNode *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSvgNode_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSvgNode *>>());
}

//  the QMetaType of QHash<QString, QSvgNode *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QSvgNode_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QSvgNode *>>());
}

//  the QMetaAssociation of QHash<QString, QSvgNode *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QSvgNode_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QSvgNode *>>());
}
