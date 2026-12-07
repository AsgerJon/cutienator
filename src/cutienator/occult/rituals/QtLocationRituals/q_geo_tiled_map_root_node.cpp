//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/6.12.0/QtLocation/private/qgeotiledmapscene_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtLocation/private/qlocationglobal_p.h>
#include <QtLocation/QtLocation>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtLocation/private/qgeotiledmapscene_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>

//  A QGeoTiledMapRootNode that Python can take functions over in. Every QGeoTiledMapRootNode
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef bool (*CuteQGeoTiledMapRootNodeCall0)(const void *, int *);
typedef void (*CuteQGeoTiledMapRootNodeCall1)(const void *, int *);
class CuteQGeoTiledMapRootNode : public QGeoTiledMapRootNode {
public:
  using QGeoTiledMapRootNode::QGeoTiledMapRootNode;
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
      CuteQGeoTiledMapRootNodeCall0 call = reinterpret_cast<CuteQGeoTiledMapRootNodeCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QSGNode::isSubtreeBlocked();
  }

  //  void QSGNode::preprocess()
  void preprocess() override {
    if (taken[1]) {
      int handled = 0;
      CuteQGeoTiledMapRootNodeCall1 call = reinterpret_cast<CuteQGeoTiledMapRootNodeCall1>(taken[1]);
      call(this, &handled);
      if (handled) return;
    }
    QSGNode::preprocess();
  }
};

//  QGeoTiledMapRootNode::QGeoTiledMapRootNode()
extern "C" Q_DECL_EXPORT
QGeoTiledMapRootNode *ritual_ZN20QGeoTiledMapRootNodeC1Ev() {
  return new CuteQGeoTiledMapRootNode();
}

//  QGeoTiledMapRootNode::~QGeoTiledMapRootNode()
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoTiledMapRootNodeD1Ev(QGeoTiledMapRootNode *self) {
  delete self;
}

//  void QGeoTiledMapRootNode::setClipRect(const QRect &rect)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoTiledMapRootNode11setClipRectERK5QRect(
    QGeoTiledMapRootNode *self,
    const QRect *rect) {
  self->setClipRect(*rect);
}

//  void QGeoTiledMapRootNode::updateTiles(QGeoTiledMapTileContainerNode
//      *root, QGeoTiledMapScenePrivate *d, double camAdjust, QQuickWindow
//      *window)
extern "C" Q_DECL_EXPORT
void ritual_ZN20QGeoTiledMapRootNode11updateTilesEP29QGeoTiledMapTileContainerNodeP24QGeoTiledMapScenePrivatedP12QQuickWindow(
    QGeoTiledMapRootNode *self,
    QGeoTiledMapTileContainerNode *root,
    QGeoTiledMapScenePrivate *d,
    double camAdjust,
    QQuickWindow *window) {
  self->updateTiles(root, d, camAdjust, window);
}

//  a Python function taken by a CuteQGeoTiledMapRootNode, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QGeoTiledMapRootNode(
    QGeoTiledMapRootNode *self,
    const char *key,
    void *call) {
  return static_cast<CuteQGeoTiledMapRootNode *>(self)->take(key, call);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member bool QGeoTiledMapRootNode::isTextureLinear
extern "C" Q_DECL_EXPORT
bool ritual_get_20QGeoTiledMapRootNode15isTextureLinear(
    QGeoTiledMapRootNode *self) {
  return self->isTextureLinear;
}

//  writes the data member bool QGeoTiledMapRootNode::isTextureLinear
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode15isTextureLinear(
    QGeoTiledMapRootNode *self,
    bool value) {
  self->isTextureLinear = value;
}

//  reads the data member QRect QGeoTiledMapRootNode::clipRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_20QGeoTiledMapRootNode8clipRect(
    QGeoTiledMapRootNode *self) {
  return &self->clipRect;
}

//  writes the data member QRect QGeoTiledMapRootNode::clipRect
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode8clipRect(
    QGeoTiledMapRootNode *self,
    const QRect *value) {
  self->clipRect = *value;
}

//  reads the data member QSGTransformNode * QGeoTiledMapRootNode::root
extern "C" Q_DECL_EXPORT
QSGTransformNode *ritual_get_20QGeoTiledMapRootNode4root(
    QGeoTiledMapRootNode *self) {
  return self->root;
}

//  writes the data member QSGTransformNode * QGeoTiledMapRootNode::root
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode4root(
    QGeoTiledMapRootNode *self,
    QSGTransformNode *value) {
  self->root = value;
}

//  reads the data member QGeoTiledMapTileContainerNode *
//      QGeoTiledMapRootNode::tiles
extern "C" Q_DECL_EXPORT
QGeoTiledMapTileContainerNode *ritual_get_20QGeoTiledMapRootNode5tiles(
    QGeoTiledMapRootNode *self) {
  return self->tiles;
}

//  writes the data member QGeoTiledMapTileContainerNode *
//      QGeoTiledMapRootNode::tiles
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode5tiles(
    QGeoTiledMapRootNode *self,
    QGeoTiledMapTileContainerNode *value) {
  self->tiles = value;
}

//  reads the data member QGeoTiledMapTileContainerNode *
//      QGeoTiledMapRootNode::wrapLeft
extern "C" Q_DECL_EXPORT
QGeoTiledMapTileContainerNode *ritual_get_20QGeoTiledMapRootNode8wrapLeft(
    QGeoTiledMapRootNode *self) {
  return self->wrapLeft;
}

//  writes the data member QGeoTiledMapTileContainerNode *
//      QGeoTiledMapRootNode::wrapLeft
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode8wrapLeft(
    QGeoTiledMapRootNode *self,
    QGeoTiledMapTileContainerNode *value) {
  self->wrapLeft = value;
}

//  reads the data member QGeoTiledMapTileContainerNode *
//      QGeoTiledMapRootNode::wrapRight
extern "C" Q_DECL_EXPORT
QGeoTiledMapTileContainerNode *ritual_get_20QGeoTiledMapRootNode9wrapRight(
    QGeoTiledMapRootNode *self) {
  return self->wrapRight;
}

//  writes the data member QGeoTiledMapTileContainerNode *
//      QGeoTiledMapRootNode::wrapRight
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode9wrapRight(
    QGeoTiledMapRootNode *self,
    QGeoTiledMapTileContainerNode *value) {
  self->wrapRight = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtLocation/private/qgeotilespec_p.h>
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  reads the data member QHash<QGeoTileSpec, QSGTexture *>
//      QGeoTiledMapRootNode::textures
extern "C" Q_DECL_EXPORT
QHash<QGeoTileSpec, QSGTexture *> *ritual_get_20QGeoTiledMapRootNode8textures(
    QGeoTiledMapRootNode *self) {
  return &self->textures;
}

//  writes the data member QHash<QGeoTileSpec, QSGTexture *>
//      QGeoTiledMapRootNode::textures
extern "C" Q_DECL_EXPORT
void ritual_set_20QGeoTiledMapRootNode8textures(
    QGeoTiledMapRootNode *self,
    const QHash<QGeoTileSpec, QSGTexture *> *value) {
  self->textures = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QGeoTiledMapRootNode, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGeoTiledMapRootNode() {
  return new QMetaType(QMetaType::fromType<QGeoTiledMapRootNode>());
}
