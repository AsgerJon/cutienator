//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeabstractrendernode_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/private/declarativeabstractrendernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtGui/qevent.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A DeclarativeAbstractRenderNode that Python can take functions over in. Every DeclarativeAbstractRenderNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef void (*CuteDeclarativeAbstractRenderNodeCall0)(const void *, const QSize *, int *);
typedef const QSize * (*CuteDeclarativeAbstractRenderNodeCall1)(const void *, int *);
typedef void (*CuteDeclarativeAbstractRenderNodeCall2)(const void *, const QRectF *, int *);
typedef void (*CuteDeclarativeAbstractRenderNodeCall3)(const void *, bool, const GLXYDataMap *, int *);
typedef void (*CuteDeclarativeAbstractRenderNodeCall4)(const void *, bool, int *);
typedef void (*CuteDeclarativeAbstractRenderNodeCall5)(const void *, const QList<QMouseEvent *> *, int *);
typedef void (*CuteDeclarativeAbstractRenderNodeCall6)(const void *, QList<MouseEventResponse> *, int *);
typedef bool (*CuteDeclarativeAbstractRenderNodeCall7)(const void *, int *);
typedef void (*CuteDeclarativeAbstractRenderNodeCall8)(const void *, int *);
class CuteDeclarativeAbstractRenderNode : public DeclarativeAbstractRenderNode {
public:
  using DeclarativeAbstractRenderNode::DeclarativeAbstractRenderNode;
  void *taken[9] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode14setTextureSizeERK5QSize")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK29DeclarativeAbstractRenderNode11textureSizeEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode7setRectERK6QRectF")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode13setSeriesDataEbRK5QHashIPK9QXYSeriesP14GLXYSeriesDataE")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode15setAntialiasingEb")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode14addMouseEventsERK5QListIP11QMouseEventE")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN29DeclarativeAbstractRenderNode23takeMouseEventResponsesER5QListI18MouseEventResponseE")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QSGNode16isSubtreeBlockedEv")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QSGNode10preprocessEv")) {
      taken[8] = call;
      return true;
    }
    return false;
  }

  //  void DeclarativeAbstractRenderNode::setTextureSize(const QSize
  //      &textureSize)
  void setTextureSize(const QSize &textureSize) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall0 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall0>(taken[0]);
      cuteCall(this, &textureSize, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  QSize DeclarativeAbstractRenderNode::textureSize() const
  QSize textureSize() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall1 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall1>(taken[1]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QSize();
  }

  //  void DeclarativeAbstractRenderNode::setRect(const QRectF &rect)
  void setRect(const QRectF &rect) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall2 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall2>(taken[2]);
      cuteCall(this, &rect, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void DeclarativeAbstractRenderNode::setSeriesData(bool mapDirty,
  //      const GLXYDataMap &dataMap)
  void setSeriesData(bool mapDirty, const GLXYDataMap &dataMap) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall3 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall3>(taken[3]);
      cuteCall(this, mapDirty, &dataMap, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void DeclarativeAbstractRenderNode::setAntialiasing(bool enable)
  void setAntialiasing(bool enable) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall4 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall4>(taken[4]);
      cuteCall(this, enable, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void DeclarativeAbstractRenderNode::addMouseEvents(const
  //      QList<QMouseEvent *> &events)
  void addMouseEvents(const QList<QMouseEvent *> &events) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall5 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall5>(taken[5]);
      cuteCall(this, &events, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  void DeclarativeAbstractRenderNode::takeMouseEventResponses(QList<Mou
  //      seEventResponse> &responses)
  void takeMouseEventResponses(
      QList<MouseEventResponse> &responses) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall6 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall6>(taken[6]);
      cuteCall(this, &responses, &cuteHandled);
      if (cuteHandled) return;
    }
  }

  //  bool QSGNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall7 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall7>(taken[7]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteDeclarativeAbstractRenderNodeCall8 cuteCall = reinterpret_cast<CuteDeclarativeAbstractRenderNodeCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QSGNode::preprocess();
  }
};

//  void DeclarativeAbstractRenderNode::setTextureSize(const QSize
//      &textureSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN29DeclarativeAbstractRenderNode14setTextureSizeERK5QSize(
    DeclarativeAbstractRenderNode *self,
    const QSize *textureSize) {
  self->setTextureSize(*textureSize);
}

//  QSize DeclarativeAbstractRenderNode::textureSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK29DeclarativeAbstractRenderNode11textureSizeEv(
    const DeclarativeAbstractRenderNode *self) {
  return new QSize(self->textureSize());
}

//  void DeclarativeAbstractRenderNode::setRect(const QRectF &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN29DeclarativeAbstractRenderNode7setRectERK6QRectF(
    DeclarativeAbstractRenderNode *self,
    const QRectF *rect) {
  self->setRect(*rect);
}

//  void DeclarativeAbstractRenderNode::setSeriesData(bool mapDirty, const
//      GLXYDataMap &dataMap)
extern "C" Q_DECL_EXPORT
void ritual_ZN29DeclarativeAbstractRenderNode13setSeriesDataEbRK5QHashIPK9QXYSeriesP14GLXYSeriesDataE(
    DeclarativeAbstractRenderNode *self,
    bool mapDirty,
    const GLXYDataMap *dataMap) {
  self->setSeriesData(mapDirty, *dataMap);
}

//  void DeclarativeAbstractRenderNode::setAntialiasing(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN29DeclarativeAbstractRenderNode15setAntialiasingEb(
    DeclarativeAbstractRenderNode *self,
    bool enable) {
  self->setAntialiasing(enable);
}

//  void DeclarativeAbstractRenderNode::addMouseEvents(const
//      QList<QMouseEvent *> &events)
extern "C" Q_DECL_EXPORT
void ritual_ZN29DeclarativeAbstractRenderNode14addMouseEventsERK5QListIP11QMouseEventE(
    DeclarativeAbstractRenderNode *self,
    const QList<QMouseEvent *> *events) {
  self->addMouseEvents(*events);
}

//  void DeclarativeAbstractRenderNode::takeMouseEventResponses(QList<MouseEv
//      entResponse> &responses)
extern "C" Q_DECL_EXPORT
void ritual_ZN29DeclarativeAbstractRenderNode23takeMouseEventResponsesER5QListI18MouseEventResponseE(
    DeclarativeAbstractRenderNode *self,
    QList<MouseEventResponse> *responses) {
  self->takeMouseEventResponses(*responses);
}

//  a Python function taken by a CuteDeclarativeAbstractRenderNode, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_DeclarativeAbstractRenderNode(
    DeclarativeAbstractRenderNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteDeclarativeAbstractRenderNode *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  DeclarativeAbstractRenderNode::DeclarativeAbstractRenderNode()
extern "C" Q_DECL_EXPORT
DeclarativeAbstractRenderNode *ritual_ZN29DeclarativeAbstractRenderNodeC1Ev() {
  return new CuteDeclarativeAbstractRenderNode();
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DeclarativeAbstractRenderNode, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DeclarativeAbstractRenderNode() {
  return new QMetaType(QMetaType::fromType<DeclarativeAbstractRenderNode>());
}
