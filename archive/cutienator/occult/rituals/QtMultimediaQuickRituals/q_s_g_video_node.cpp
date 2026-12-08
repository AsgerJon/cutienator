//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimediaQuick/6.12.0/QtMultimediaQuick/private/qsgvideonode_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimediaQuick/private/qtmultimediaquickglobal_p.h>
#include <QtMultimediaQuick/QtMultimediaQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimediaQuick/private/qsgvideonode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>

//  A QSGVideoNode that Python can take functions over in. Every QSGVideoNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQSGVideoNodeCall0)(const void *, int *);
typedef void (*CuteQSGVideoNodeCall1)(const void *, int *);
class CuteQSGVideoNode : public QSGVideoNode {
public:
  using QSGVideoNode::QSGVideoNode;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK7QSGNode16isSubtreeBlockedEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QSGNode10preprocessEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  bool QSGNode::isSubtreeBlocked() const
  bool isSubtreeBlocked() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSGVideoNodeCall0 call = reinterpret_cast<CuteQSGVideoNodeCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int handled = 0;
      CuteQSGVideoNodeCall1 call = reinterpret_cast<CuteQSGVideoNodeCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QSGNode::preprocess();
  }
};

//  QSGVideoNode::~QSGVideoNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QSGVideoNodeD1Ev(QSGVideoNode *self) {
  delete self;
}

//  QVideoFrameFormat::PixelFormat QSGVideoNode::pixelFormat() const
extern "C" Q_DECL_EXPORT
QVideoFrameFormat::PixelFormat ritual_ZNK12QSGVideoNode11pixelFormatEv(
    const QSGVideoNode *self) {
  return self->pixelFormat();
}

//  a Python function taken by a CuteQSGVideoNode, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSGVideoNode(
    QSGVideoNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSGVideoNode *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>
#include <QtMultimedia/QtMultimedia>
#include <QtMultimedia/private/qvideotransformation_p.h>
#include <QtMultimedia/qvideoframeformat.h>

//  reads the data member QQuickVideoOutput * QSGVideoNode::m_parent
extern "C" Q_DECL_EXPORT
QQuickVideoOutput *ritual_get_12QSGVideoNode8m_parent(QSGVideoNode *self) {
  return self->m_parent;
}

//  writes the data member QQuickVideoOutput * QSGVideoNode::m_parent
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode8m_parent(
    QSGVideoNode *self,
    QQuickVideoOutput *value) {
  self->m_parent = value;
}

//  reads the data member QRectF QSGVideoNode::m_rect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_12QSGVideoNode6m_rect(QSGVideoNode *self) {
  return &self->m_rect;
}

//  writes the data member QRectF QSGVideoNode::m_rect
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode6m_rect(
    QSGVideoNode *self,
    const QRectF *value) {
  self->m_rect = *value;
}

//  reads the data member QRectF QSGVideoNode::m_textureRect
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_12QSGVideoNode13m_textureRect(QSGVideoNode *self) {
  return &self->m_textureRect;
}

//  writes the data member QRectF QSGVideoNode::m_textureRect
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode13m_textureRect(
    QSGVideoNode *self,
    const QRectF *value) {
  self->m_textureRect = *value;
}

//  reads the data member VideoTransformation
//      QSGVideoNode::m_videoOutputTransformation
extern "C" Q_DECL_EXPORT
VideoTransformation *ritual_get_12QSGVideoNode27m_videoOutputTransformation(
    QSGVideoNode *self) {
  return &self->m_videoOutputTransformation;
}

//  writes the data member VideoTransformation
//      QSGVideoNode::m_videoOutputTransformation
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode27m_videoOutputTransformation(
    QSGVideoNode *self,
    const VideoTransformation *value) {
  self->m_videoOutputTransformation = *value;
}

//  reads the data member VideoTransformation
//      QSGVideoNode::m_frameTransformation
extern "C" Q_DECL_EXPORT
VideoTransformation *ritual_get_12QSGVideoNode21m_frameTransformation(
    QSGVideoNode *self) {
  return &self->m_frameTransformation;
}

//  writes the data member VideoTransformation
//      QSGVideoNode::m_frameTransformation
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode21m_frameTransformation(
    QSGVideoNode *self,
    const VideoTransformation *value) {
  self->m_frameTransformation = *value;
}

//  reads the data member QVideoFrameFormat QSGVideoNode::m_videoFormat
extern "C" Q_DECL_EXPORT
QVideoFrameFormat *ritual_get_12QSGVideoNode13m_videoFormat(
    QSGVideoNode *self) {
  return &self->m_videoFormat;
}

//  writes the data member QVideoFrameFormat QSGVideoNode::m_videoFormat
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode13m_videoFormat(
    QSGVideoNode *self,
    const QVideoFrameFormat *value) {
  self->m_videoFormat = *value;
}

//  reads the data member QSGVideoMaterial * QSGVideoNode::m_material
extern "C" Q_DECL_EXPORT
QSGVideoMaterial *ritual_get_12QSGVideoNode10m_material(QSGVideoNode *self) {
  return self->m_material;
}

//  writes the data member QSGVideoMaterial * QSGVideoNode::m_material
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode10m_material(
    QSGVideoNode *self,
    QSGVideoMaterial *value) {
  self->m_material = value;
}

//  reads the data member QSGInternalTextNode *
//      QSGVideoNode::m_subtitleTextNode
extern "C" Q_DECL_EXPORT
QSGInternalTextNode *ritual_get_12QSGVideoNode18m_subtitleTextNode(
    QSGVideoNode *self) {
  return self->m_subtitleTextNode;
}

//  writes the data member QSGInternalTextNode *
//      QSGVideoNode::m_subtitleTextNode
extern "C" Q_DECL_EXPORT
void ritual_set_12QSGVideoNode18m_subtitleTextNode(
    QSGVideoNode *self,
    QSGInternalTextNode *value) {
  self->m_subtitleTextNode = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSGVideoNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSGVideoNode() {
  return new QMetaType(QMetaType::fromType<QSGVideoNode>());
}
