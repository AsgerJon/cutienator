//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/ui4_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/ui4_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  DomGradientStop::DomGradientStop()
extern "C" Q_DECL_EXPORT
DomGradientStop *ritual_ZN15DomGradientStopC1Ev() {
  return new DomGradientStop();
}

//  DomGradientStop::~DomGradientStop()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomGradientStopD1Ev(DomGradientStop *self) {
  delete self;
}

//  void DomGradientStop::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomGradientStop4readER16QXmlStreamReader(
    DomGradientStop *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomGradientStop::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15DomGradientStop5writeER16QXmlStreamWriterRK7QString(
    const DomGradientStop *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomGradientStop::hasAttributePosition() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomGradientStop20hasAttributePositionEv(
    const DomGradientStop *self) {
  return self->hasAttributePosition();
}

//  double DomGradientStop::attributePosition() const
extern "C" Q_DECL_EXPORT
double ritual_ZNK15DomGradientStop17attributePositionEv(
    const DomGradientStop *self) {
  return self->attributePosition();
}

//  void DomGradientStop::setAttributePosition(double a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomGradientStop20setAttributePositionEd(
    DomGradientStop *self,
    double a) {
  self->setAttributePosition(a);
}

//  void DomGradientStop::clearAttributePosition()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomGradientStop22clearAttributePositionEv(
    DomGradientStop *self) {
  self->clearAttributePosition();
}

//  DomColor *DomGradientStop::elementColor() const
extern "C" Q_DECL_EXPORT
DomColor *ritual_ZNK15DomGradientStop12elementColorEv(
    const DomGradientStop *self) {
  return self->elementColor();
}

//  DomColor *DomGradientStop::takeElementColor()
extern "C" Q_DECL_EXPORT
DomColor *ritual_ZN15DomGradientStop16takeElementColorEv(
    DomGradientStop *self) {
  return self->takeElementColor();
}

//  void DomGradientStop::setElementColor(DomColor *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomGradientStop15setElementColorEP8DomColor(
    DomGradientStop *self,
    DomColor *a) {
  self->setElementColor(a);
}

//  bool DomGradientStop::hasElementColor() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomGradientStop15hasElementColorEv(
    const DomGradientStop *self) {
  return self->hasElementColor();
}

//  void DomGradientStop::clearElementColor()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomGradientStop17clearElementColorEv(DomGradientStop *self) {
  self->clearElementColor();
}

//  QList<DomGradientStop *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomGradientStop *> *ritual_list_make_DomGradientStop_ptr() {
  return new QList<DomGradientStop *>();
}

//  void QList<DomGradientStop *>::append(const DomGradientStop * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomGradientStop_ptr(
    QList<DomGradientStop *> *self,
    DomGradientStop *element) {
  self->append(element);
}

//  qsizetype QList<DomGradientStop *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomGradientStop_ptr(
    const QList<DomGradientStop *> *self) {
  return self->size();
}

//  const DomGradientStop * &QList<DomGradientStop *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomGradientStop *ritual_list_at_DomGradientStop_ptr(
    const QList<DomGradientStop *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomGradientStop *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomGradientStop_ptr(QList<DomGradientStop *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member double DomGradientStop::m_attr_position
extern "C" Q_DECL_EXPORT
double ritual_get_15DomGradientStop15m_attr_position(DomGradientStop *self) {
  return self->m_attr_position;
}

//  writes the data member double DomGradientStop::m_attr_position
extern "C" Q_DECL_EXPORT
void ritual_set_15DomGradientStop15m_attr_position(
    DomGradientStop *self,
    double value) {
  self->m_attr_position = value;
}

//  reads the data member bool DomGradientStop::m_has_attr_position
extern "C" Q_DECL_EXPORT
bool ritual_get_15DomGradientStop19m_has_attr_position(
    DomGradientStop *self) {
  return self->m_has_attr_position;
}

//  writes the data member bool DomGradientStop::m_has_attr_position
extern "C" Q_DECL_EXPORT
void ritual_set_15DomGradientStop19m_has_attr_position(
    DomGradientStop *self,
    bool value) {
  self->m_has_attr_position = value;
}

//  reads the data member uint DomGradientStop::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_15DomGradientStop10m_children(DomGradientStop *self) {
  return self->m_children;
}

//  writes the data member uint DomGradientStop::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_15DomGradientStop10m_children(
    DomGradientStop *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member DomColor * DomGradientStop::m_color
extern "C" Q_DECL_EXPORT
DomColor *ritual_get_15DomGradientStop7m_color(DomGradientStop *self) {
  return self->m_color;
}

//  writes the data member DomColor * DomGradientStop::m_color
extern "C" Q_DECL_EXPORT
void ritual_set_15DomGradientStop7m_color(
    DomGradientStop *self,
    DomColor *value) {
  self->m_color = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomGradientStop, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomGradientStop() {
  return new QMetaType(QMetaType::fromType<DomGradientStop>());
}

//  the QMetaType of QList<DomGradientStop *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomGradientStop_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomGradientStop *>>());
}

//  the QMetaSequence of QList<DomGradientStop *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomGradientStop_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomGradientStop *>>());
}
