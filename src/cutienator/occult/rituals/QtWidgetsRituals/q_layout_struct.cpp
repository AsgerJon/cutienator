//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qlayoutengine_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qlayoutengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void QLayoutStruct::init(int stretchFactor, int minSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLayoutStruct4initEii(
    QLayoutStruct *self,
    int stretchFactor,
    int minSize) {
  self->init(stretchFactor, minSize);
}

//  int QLayoutStruct::smartSizeHint()
extern "C" Q_DECL_EXPORT
int ritual_ZN13QLayoutStruct13smartSizeHintEv(QLayoutStruct *self) {
  return self->smartSizeHint();
}

//  int QLayoutStruct::effectiveSpacer(int uniformSpacer) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QLayoutStruct15effectiveSpacerEi(
    const QLayoutStruct *self,
    int uniformSpacer) {
  return self->effectiveSpacer(uniformSpacer);
}

//  QLayoutStruct::~QLayoutStruct()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QLayoutStructD1Ev(QLayoutStruct *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QLayoutStruct::QLayoutStruct()
extern "C" Q_DECL_EXPORT
QLayoutStruct *ritual_ZN13QLayoutStructC1Ev() {
  return new QLayoutStruct();
}

//  QLayoutStruct::QLayoutStruct(const QLayoutStruct &other)
extern "C" Q_DECL_EXPORT
QLayoutStruct *ritual_ZN13QLayoutStructC1ERKS_(const QLayoutStruct *other) {
  return new QLayoutStruct(*other);
}

//  reads the data member int QLayoutStruct::stretch
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct7stretch(QLayoutStruct *self) {
  return self->stretch;
}

//  writes the data member int QLayoutStruct::stretch
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct7stretch(QLayoutStruct *self, int value) {
  self->stretch = value;
}

//  reads the data member int QLayoutStruct::sizeHint
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct8sizeHint(QLayoutStruct *self) {
  return self->sizeHint;
}

//  writes the data member int QLayoutStruct::sizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct8sizeHint(QLayoutStruct *self, int value) {
  self->sizeHint = value;
}

//  reads the data member int QLayoutStruct::maximumSize
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct11maximumSize(QLayoutStruct *self) {
  return self->maximumSize;
}

//  writes the data member int QLayoutStruct::maximumSize
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct11maximumSize(
    QLayoutStruct *self,
    int value) {
  self->maximumSize = value;
}

//  reads the data member int QLayoutStruct::minimumSize
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct11minimumSize(QLayoutStruct *self) {
  return self->minimumSize;
}

//  writes the data member int QLayoutStruct::minimumSize
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct11minimumSize(
    QLayoutStruct *self,
    int value) {
  self->minimumSize = value;
}

//  reads the data member int QLayoutStruct::spacing
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct7spacing(QLayoutStruct *self) {
  return self->spacing;
}

//  writes the data member int QLayoutStruct::spacing
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct7spacing(QLayoutStruct *self, int value) {
  self->spacing = value;
}

//  reads the data member bool QLayoutStruct::expansive
extern "C" Q_DECL_EXPORT
bool ritual_get_13QLayoutStruct9expansive(QLayoutStruct *self) {
  return self->expansive;
}

//  writes the data member bool QLayoutStruct::expansive
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct9expansive(QLayoutStruct *self, bool value) {
  self->expansive = value;
}

//  reads the data member bool QLayoutStruct::empty
extern "C" Q_DECL_EXPORT
bool ritual_get_13QLayoutStruct5empty(QLayoutStruct *self) {
  return self->empty;
}

//  writes the data member bool QLayoutStruct::empty
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct5empty(QLayoutStruct *self, bool value) {
  self->empty = value;
}

//  reads the data member bool QLayoutStruct::done
extern "C" Q_DECL_EXPORT
bool ritual_get_13QLayoutStruct4done(QLayoutStruct *self) {
  return self->done;
}

//  writes the data member bool QLayoutStruct::done
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct4done(QLayoutStruct *self, bool value) {
  self->done = value;
}

//  reads the data member int QLayoutStruct::pos
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct3pos(QLayoutStruct *self) {
  return self->pos;
}

//  writes the data member int QLayoutStruct::pos
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct3pos(QLayoutStruct *self, int value) {
  self->pos = value;
}

//  reads the data member int QLayoutStruct::size
extern "C" Q_DECL_EXPORT
int ritual_get_13QLayoutStruct4size(QLayoutStruct *self) {
  return self->size;
}

//  writes the data member int QLayoutStruct::size
extern "C" Q_DECL_EXPORT
void ritual_set_13QLayoutStruct4size(QLayoutStruct *self, int value) {
  self->size = value;
}

//  QList<QLayoutStruct>::QList()
extern "C" Q_DECL_EXPORT
QList<QLayoutStruct> *ritual_list_make_QLayoutStruct() {
  return new QList<QLayoutStruct>();
}

//  void QList<QLayoutStruct>::append(const QLayoutStruct &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QLayoutStruct(
    QList<QLayoutStruct> *self,
    const QLayoutStruct *element) {
  self->append(*element);
}

//  qsizetype QList<QLayoutStruct>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QLayoutStruct(const QList<QLayoutStruct> *self) {
  return self->size();
}

//  const QLayoutStruct &QList<QLayoutStruct>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QLayoutStruct *ritual_list_at_QLayoutStruct(
    const QList<QLayoutStruct> *self,
    long long index) {
  return new QLayoutStruct(self->at(index));
}

//  QList<QLayoutStruct>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QLayoutStruct(QList<QLayoutStruct> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLayoutStruct, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLayoutStruct() {
  return new QMetaType(QMetaType::fromType<QLayoutStruct>());
}

//  the QMetaType of QList<QLayoutStruct>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QLayoutStruct() {
  return new QMetaType(QMetaType::fromType<QList<QLayoutStruct>>());
}

//  the QMetaSequence of QList<QLayoutStruct>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QLayoutStruct() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QLayoutStruct>>());
}
