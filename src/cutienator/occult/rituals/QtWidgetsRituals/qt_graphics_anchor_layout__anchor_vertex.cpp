//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsanchorlayout_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsanchorlayout_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <cstring>

//  A QtGraphicsAnchorLayout::AnchorVertex that Python can take functions over in. Every QtGraphicsAnchorLayout::AnchorVertex
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(graphicsview)
#if defined(QT_DEBUG)
typedef QString * (*CuteQtGraphicsAnchorLayout_AnchorVertexCall0)(const void *, int *);
#endif  // defined(QT_DEBUG)
#endif  // QT_CONFIG(graphicsview)
class CuteQtGraphicsAnchorLayout_AnchorVertex : public QtGraphicsAnchorLayout::AnchorVertex {
public:
  using QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex;
  CuteQtGraphicsAnchorLayout_AnchorVertex(const QtGraphicsAnchorLayout::AnchorVertex & other) : QtGraphicsAnchorLayout::AnchorVertex(other) {}
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(graphicsview)
#if defined(QT_DEBUG)
    if (!std::strcmp(key, "_ZNK22QtGraphicsAnchorLayout12AnchorVertex8toStringEv")) {
      taken[0] = call;
      return true;
    }
#endif  // defined(QT_DEBUG)
#endif  // QT_CONFIG(graphicsview)
    return false;
  }

#if QT_CONFIG(graphicsview)
#if defined(QT_DEBUG)
  //  QString QtGraphicsAnchorLayout::AnchorVertex::toString() const
  QString toString() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQtGraphicsAnchorLayout_AnchorVertexCall0 call = reinterpret_cast<CuteQtGraphicsAnchorLayout_AnchorVertexCall0>(taken[0]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return QtGraphicsAnchorLayout::AnchorVertex::toString();
  }
#endif  // defined(QT_DEBUG)
#endif  // QT_CONFIG(graphicsview)
};

//  QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex(QGraphicsLayoutItem
//      *item, Qt::AnchorPoint edge)
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorVertex *ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexC1EP19QGraphicsLayoutItemN2Qt11AnchorPointE(
    QGraphicsLayoutItem *item,
    Qt::AnchorPoint edge) {
  return new CuteQtGraphicsAnchorLayout_AnchorVertex(item, edge);
}

//  QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex()
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorVertex *ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexC1Ev() {
  return new CuteQtGraphicsAnchorLayout_AnchorVertex();
}

//  QtGraphicsAnchorLayout::AnchorVertex::~AnchorVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexD1Ev(
    QtGraphicsAnchorLayout::AnchorVertex *self) {
  delete self;
}

#if defined(QT_DEBUG)
//  QString QtGraphicsAnchorLayout::AnchorVertex::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK22QtGraphicsAnchorLayout12AnchorVertex8toStringEv(
    const QtGraphicsAnchorLayout::AnchorVertex *self) {
  return new QString(self->toString());
}
#endif  // defined(QT_DEBUG)

//  a Python function taken by a CuteQtGraphicsAnchorLayout_AnchorVertex, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QtGraphicsAnchorLayout_AnchorVertex(
    QtGraphicsAnchorLayout::AnchorVertex *self,
    const char *key,
    void *call) {
  return static_cast<CuteQtGraphicsAnchorLayout_AnchorVertex *>(self)->take(key, call);
}

#if defined(QT_DEBUG)
//  QString QtGraphicsAnchorLayout::AnchorVertex::toString() const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK22QtGraphicsAnchorLayout12AnchorVertex8toStringEv(
    const QtGraphicsAnchorLayout::AnchorVertex *self) {
  return new QString(self->QtGraphicsAnchorLayout::AnchorVertex::toString());
}
#endif  // defined(QT_DEBUG)

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtCore/qlist.h>

//  QtGraphicsAnchorLayout::AnchorVertex::AnchorVertex(const
//      QtGraphicsAnchorLayout::AnchorVertex &other)
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorVertex *ritual_ZN22QtGraphicsAnchorLayout12AnchorVertexC1ERKS0_(
    const QtGraphicsAnchorLayout::AnchorVertex *other) {
  return new CuteQtGraphicsAnchorLayout_AnchorVertex(*other);
}

//  reads the data member QGraphicsLayoutItem *
//      QtGraphicsAnchorLayout::AnchorVertex::m_item
extern "C" Q_DECL_EXPORT
QGraphicsLayoutItem *ritual_get_22QtGraphicsAnchorLayout12AnchorVertex6m_item(
    QtGraphicsAnchorLayout::AnchorVertex *self) {
  return self->m_item;
}

//  writes the data member QGraphicsLayoutItem *
//      QtGraphicsAnchorLayout::AnchorVertex::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout12AnchorVertex6m_item(
    QtGraphicsAnchorLayout::AnchorVertex *self,
    QGraphicsLayoutItem *value) {
  self->m_item = value;
}

//  reads the data member Qt::AnchorPoint
//      QtGraphicsAnchorLayout::AnchorVertex::m_edge
extern "C" Q_DECL_EXPORT
Qt::AnchorPoint ritual_get_22QtGraphicsAnchorLayout12AnchorVertex6m_edge(
    QtGraphicsAnchorLayout::AnchorVertex *self) {
  return self->m_edge;
}

//  writes the data member Qt::AnchorPoint
//      QtGraphicsAnchorLayout::AnchorVertex::m_edge
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout12AnchorVertex6m_edge(
    QtGraphicsAnchorLayout::AnchorVertex *self,
    Qt::AnchorPoint value) {
  self->m_edge = value;
}

//  reads the data member qreal
//      QtGraphicsAnchorLayout::AnchorVertex::distance
extern "C" Q_DECL_EXPORT
qreal ritual_get_22QtGraphicsAnchorLayout12AnchorVertex8distance(
    QtGraphicsAnchorLayout::AnchorVertex *self) {
  return self->distance;
}

//  writes the data member qreal
//      QtGraphicsAnchorLayout::AnchorVertex::distance
extern "C" Q_DECL_EXPORT
void ritual_set_22QtGraphicsAnchorLayout12AnchorVertex8distance(
    QtGraphicsAnchorLayout::AnchorVertex *self,
    qreal value) {
  self->distance = value;
}

//  QList<QtGraphicsAnchorLayout::AnchorVertex *>::QList()
extern "C" Q_DECL_EXPORT
QList<QtGraphicsAnchorLayout::AnchorVertex *> *ritual_list_make_QtGraphicsAnchorLayout__AnchorVertex_ptr() {
  return new QList<QtGraphicsAnchorLayout::AnchorVertex *>();
}

//  void QList<QtGraphicsAnchorLayout::AnchorVertex *>::append(const
//      QtGraphicsAnchorLayout::AnchorVertex * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtGraphicsAnchorLayout__AnchorVertex_ptr(
    QList<QtGraphicsAnchorLayout::AnchorVertex *> *self,
    QtGraphicsAnchorLayout::AnchorVertex *element) {
  self->append(element);
}

//  qsizetype QList<QtGraphicsAnchorLayout::AnchorVertex *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtGraphicsAnchorLayout__AnchorVertex_ptr(
    const QList<QtGraphicsAnchorLayout::AnchorVertex *> *self) {
  return self->size();
}

//  const QtGraphicsAnchorLayout::AnchorVertex *
//      &QList<QtGraphicsAnchorLayout::AnchorVertex *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QtGraphicsAnchorLayout::AnchorVertex *ritual_list_at_QtGraphicsAnchorLayout__AnchorVertex_ptr(
    const QList<QtGraphicsAnchorLayout::AnchorVertex *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QtGraphicsAnchorLayout::AnchorVertex *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtGraphicsAnchorLayout__AnchorVertex_ptr(
    QList<QtGraphicsAnchorLayout::AnchorVertex *> *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QtGraphicsAnchorLayout::AnchorVertex, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtGraphicsAnchorLayout_AnchorVertex() {
  return new QMetaType(QMetaType::fromType<QtGraphicsAnchorLayout::AnchorVertex>());
}

//  the QMetaType of QList<QtGraphicsAnchorLayout::AnchorVertex *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QtGraphicsAnchorLayout__AnchorVertex_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QtGraphicsAnchorLayout::AnchorVertex *>>());
}

//  the QMetaSequence of QList<QtGraphicsAnchorLayout::AnchorVertex *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QtGraphicsAnchorLayout__AnchorVertex_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QtGraphicsAnchorLayout::AnchorVertex *>>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
