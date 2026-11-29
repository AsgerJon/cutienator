//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h, Qt 6.12.0. Edited by
//  hand on 2026-11-25: added by hand, rituals for functions the generator
//  leaves out: 1. Kept as it is when the generator runs again.
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qgridlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QGridLayoutBox::QGridLayoutBox()
extern "C" Q_DECL_EXPORT
QGridLayoutBox *ritual_ZN14QGridLayoutBoxC1Ev() {
  return new QGridLayoutBox();
}

//  void QGridLayoutBox::add(const QGridLayoutBox &other, int stretch, qreal
//      spacing)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGridLayoutBox3addERKS_id(
    QGridLayoutBox *self,
    const QGridLayoutBox *other,
    int stretch,
    qreal spacing) {
  self->add(*other, stretch, spacing);
}

//  void QGridLayoutBox::combine(const QGridLayoutBox &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGridLayoutBox7combineERKS_(
    QGridLayoutBox *self,
    const QGridLayoutBox *other) {
  self->combine(*other);
}

//  void QGridLayoutBox::normalize()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGridLayoutBox9normalizeEv(QGridLayoutBox *self) {
  self->normalize();
}

//  const qreal &QGridLayoutBox::q_sizes(int which) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK14QGridLayoutBox7q_sizesEi(
    const QGridLayoutBox *self,
    int which) {
  return self->q_sizes(which);
}

//  QGridLayoutBox::~QGridLayoutBox()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QGridLayoutBoxD1Ev(QGridLayoutBox *self) {
  delete self;
}

//  qreal &QGridLayoutBox::q_sizes(int which)
extern "C" Q_DECL_EXPORT
qreal *ritual_ZN14QGridLayoutBox7q_sizesEi(
    QGridLayoutBox *self,
    int which) {
  return &(self->q_sizes(which));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QGridLayoutBox::QGridLayoutBox(const QGridLayoutBox &other)
extern "C" Q_DECL_EXPORT
QGridLayoutBox *ritual_ZN14QGridLayoutBoxC1ERKS_(
    const QGridLayoutBox *other) {
  return new QGridLayoutBox(*other);
}

//  reads the data member qreal QGridLayoutBox::q_minimumSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QGridLayoutBox13q_minimumSize(QGridLayoutBox *self) {
  return self->q_minimumSize;
}

//  writes the data member qreal QGridLayoutBox::q_minimumSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QGridLayoutBox13q_minimumSize(
    QGridLayoutBox *self,
    qreal value) {
  self->q_minimumSize = value;
}

//  reads the data member qreal QGridLayoutBox::q_preferredSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QGridLayoutBox15q_preferredSize(QGridLayoutBox *self) {
  return self->q_preferredSize;
}

//  writes the data member qreal QGridLayoutBox::q_preferredSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QGridLayoutBox15q_preferredSize(
    QGridLayoutBox *self,
    qreal value) {
  self->q_preferredSize = value;
}

//  reads the data member qreal QGridLayoutBox::q_maximumSize
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QGridLayoutBox13q_maximumSize(QGridLayoutBox *self) {
  return self->q_maximumSize;
}

//  writes the data member qreal QGridLayoutBox::q_maximumSize
extern "C" Q_DECL_EXPORT
void ritual_set_14QGridLayoutBox13q_maximumSize(
    QGridLayoutBox *self,
    qreal value) {
  self->q_maximumSize = value;
}

//  reads the data member qreal QGridLayoutBox::q_minimumDescent
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QGridLayoutBox16q_minimumDescent(QGridLayoutBox *self) {
  return self->q_minimumDescent;
}

//  writes the data member qreal QGridLayoutBox::q_minimumDescent
extern "C" Q_DECL_EXPORT
void ritual_set_14QGridLayoutBox16q_minimumDescent(
    QGridLayoutBox *self,
    qreal value) {
  self->q_minimumDescent = value;
}

//  reads the data member qreal QGridLayoutBox::q_minimumAscent
extern "C" Q_DECL_EXPORT
qreal ritual_get_14QGridLayoutBox15q_minimumAscent(QGridLayoutBox *self) {
  return self->q_minimumAscent;
}

//  writes the data member qreal QGridLayoutBox::q_minimumAscent
extern "C" Q_DECL_EXPORT
void ritual_set_14QGridLayoutBox15q_minimumAscent(
    QGridLayoutBox *self,
    qreal value) {
  self->q_minimumAscent = value;
}

//  QList<QGridLayoutBox>::QList()
extern "C" Q_DECL_EXPORT
QList<QGridLayoutBox> *ritual_list_make_QGridLayoutBox() {
  return new QList<QGridLayoutBox>();
}

//  void QList<QGridLayoutBox>::append(const QGridLayoutBox &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QGridLayoutBox(
    QList<QGridLayoutBox> *self,
    const QGridLayoutBox *element) {
  self->append(*element);
}

//  qsizetype QList<QGridLayoutBox>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QGridLayoutBox(
    const QList<QGridLayoutBox> *self) {
  return self->size();
}

//  const QGridLayoutBox &QList<QGridLayoutBox>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QGridLayoutBox *ritual_list_at_QGridLayoutBox(
    const QList<QGridLayoutBox> *self,
    long long index) {
  return new QGridLayoutBox(self->at(index));
}

//  QList<QGridLayoutBox>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QGridLayoutBox(QList<QGridLayoutBox> *self) {
  delete self;
}
