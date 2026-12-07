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

//  DomCustomWidget::DomCustomWidget()
extern "C" Q_DECL_EXPORT
DomCustomWidget *ritual_ZN15DomCustomWidgetC1Ev() {
  return new DomCustomWidget();
}

//  DomCustomWidget::~DomCustomWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidgetD1Ev(DomCustomWidget *self) {
  delete self;
}

//  void DomCustomWidget::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget4readER16QXmlStreamReader(
    DomCustomWidget *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomCustomWidget::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK15DomCustomWidget5writeER16QXmlStreamWriterRK7QString(
    const DomCustomWidget *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QString DomCustomWidget::elementClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomCustomWidget12elementClassEv(
    const DomCustomWidget *self) {
  return new QString(self->elementClass());
}

//  void DomCustomWidget::setElementClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget15setElementClassERK7QString(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementClass(*a);
}

//  bool DomCustomWidget::hasElementClass() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget15hasElementClassEv(
    const DomCustomWidget *self) {
  return self->hasElementClass();
}

//  void DomCustomWidget::clearElementClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget17clearElementClassEv(DomCustomWidget *self) {
  self->clearElementClass();
}

//  QString DomCustomWidget::elementExtends() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomCustomWidget14elementExtendsEv(
    const DomCustomWidget *self) {
  return new QString(self->elementExtends());
}

//  void DomCustomWidget::setElementExtends(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget17setElementExtendsERK7QString(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementExtends(*a);
}

//  bool DomCustomWidget::hasElementExtends() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget17hasElementExtendsEv(
    const DomCustomWidget *self) {
  return self->hasElementExtends();
}

//  void DomCustomWidget::clearElementExtends()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget19clearElementExtendsEv(
    DomCustomWidget *self) {
  self->clearElementExtends();
}

//  DomHeader *DomCustomWidget::elementHeader() const
extern "C" Q_DECL_EXPORT
DomHeader *ritual_ZNK15DomCustomWidget13elementHeaderEv(
    const DomCustomWidget *self) {
  return self->elementHeader();
}

//  DomHeader *DomCustomWidget::takeElementHeader()
extern "C" Q_DECL_EXPORT
DomHeader *ritual_ZN15DomCustomWidget17takeElementHeaderEv(
    DomCustomWidget *self) {
  return self->takeElementHeader();
}

//  void DomCustomWidget::setElementHeader(DomHeader *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget16setElementHeaderEP9DomHeader(
    DomCustomWidget *self,
    DomHeader *a) {
  self->setElementHeader(a);
}

//  bool DomCustomWidget::hasElementHeader() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget16hasElementHeaderEv(
    const DomCustomWidget *self) {
  return self->hasElementHeader();
}

//  void DomCustomWidget::clearElementHeader()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget18clearElementHeaderEv(
    DomCustomWidget *self) {
  self->clearElementHeader();
}

//  DomSize *DomCustomWidget::elementSizeHint() const
extern "C" Q_DECL_EXPORT
DomSize *ritual_ZNK15DomCustomWidget15elementSizeHintEv(
    const DomCustomWidget *self) {
  return self->elementSizeHint();
}

//  DomSize *DomCustomWidget::takeElementSizeHint()
extern "C" Q_DECL_EXPORT
DomSize *ritual_ZN15DomCustomWidget19takeElementSizeHintEv(
    DomCustomWidget *self) {
  return self->takeElementSizeHint();
}

//  void DomCustomWidget::setElementSizeHint(DomSize *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget18setElementSizeHintEP7DomSize(
    DomCustomWidget *self,
    DomSize *a) {
  self->setElementSizeHint(a);
}

//  bool DomCustomWidget::hasElementSizeHint() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget18hasElementSizeHintEv(
    const DomCustomWidget *self) {
  return self->hasElementSizeHint();
}

//  void DomCustomWidget::clearElementSizeHint()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget20clearElementSizeHintEv(
    DomCustomWidget *self) {
  self->clearElementSizeHint();
}

//  QString DomCustomWidget::elementAddPageMethod() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomCustomWidget20elementAddPageMethodEv(
    const DomCustomWidget *self) {
  return new QString(self->elementAddPageMethod());
}

//  void DomCustomWidget::setElementAddPageMethod(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget23setElementAddPageMethodERK7QString(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementAddPageMethod(*a);
}

//  bool DomCustomWidget::hasElementAddPageMethod() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget23hasElementAddPageMethodEv(
    const DomCustomWidget *self) {
  return self->hasElementAddPageMethod();
}

//  void DomCustomWidget::clearElementAddPageMethod()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget25clearElementAddPageMethodEv(
    DomCustomWidget *self) {
  self->clearElementAddPageMethod();
}

//  int DomCustomWidget::elementContainer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK15DomCustomWidget16elementContainerEv(
    const DomCustomWidget *self) {
  return self->elementContainer();
}

//  void DomCustomWidget::setElementContainer(int a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget19setElementContainerEi(
    DomCustomWidget *self,
    int a) {
  self->setElementContainer(a);
}

//  bool DomCustomWidget::hasElementContainer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget19hasElementContainerEv(
    const DomCustomWidget *self) {
  return self->hasElementContainer();
}

//  void DomCustomWidget::clearElementContainer()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget21clearElementContainerEv(
    DomCustomWidget *self) {
  self->clearElementContainer();
}

//  QString DomCustomWidget::elementPixmap() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15DomCustomWidget13elementPixmapEv(
    const DomCustomWidget *self) {
  return new QString(self->elementPixmap());
}

//  void DomCustomWidget::setElementPixmap(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget16setElementPixmapERK7QString(
    DomCustomWidget *self,
    const QString *a) {
  self->setElementPixmap(*a);
}

//  bool DomCustomWidget::hasElementPixmap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget16hasElementPixmapEv(
    const DomCustomWidget *self) {
  return self->hasElementPixmap();
}

//  void DomCustomWidget::clearElementPixmap()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget18clearElementPixmapEv(
    DomCustomWidget *self) {
  self->clearElementPixmap();
}

//  DomSlots *DomCustomWidget::elementSlots() const
extern "C" Q_DECL_EXPORT
DomSlots *ritual_ZNK15DomCustomWidget12elementSlotsEv(
    const DomCustomWidget *self) {
  return self->elementSlots();
}

//  DomSlots *DomCustomWidget::takeElementSlots()
extern "C" Q_DECL_EXPORT
DomSlots *ritual_ZN15DomCustomWidget16takeElementSlotsEv(
    DomCustomWidget *self) {
  return self->takeElementSlots();
}

//  void DomCustomWidget::setElementSlots(DomSlots *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget15setElementSlotsEP8DomSlots(
    DomCustomWidget *self,
    DomSlots *a) {
  self->setElementSlots(a);
}

//  bool DomCustomWidget::hasElementSlots() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget15hasElementSlotsEv(
    const DomCustomWidget *self) {
  return self->hasElementSlots();
}

//  void DomCustomWidget::clearElementSlots()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget17clearElementSlotsEv(DomCustomWidget *self) {
  self->clearElementSlots();
}

//  DomPropertySpecifications
//      *DomCustomWidget::elementPropertyspecifications() const
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_ZNK15DomCustomWidget29elementPropertyspecificationsEv(
    const DomCustomWidget *self) {
  return self->elementPropertyspecifications();
}

//  DomPropertySpecifications
//      *DomCustomWidget::takeElementPropertyspecifications()
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_ZN15DomCustomWidget33takeElementPropertyspecificationsEv(
    DomCustomWidget *self) {
  return self->takeElementPropertyspecifications();
}

//  void DomCustomWidget::setElementPropertyspecifications(DomPropertySpecifi
//      cations *a)
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget32setElementPropertyspecificationsEP25DomPropertySpecifications(
    DomCustomWidget *self,
    DomPropertySpecifications *a) {
  self->setElementPropertyspecifications(a);
}

//  bool DomCustomWidget::hasElementPropertyspecifications() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15DomCustomWidget32hasElementPropertyspecificationsEv(
    const DomCustomWidget *self) {
  return self->hasElementPropertyspecifications();
}

//  void DomCustomWidget::clearElementPropertyspecifications()
extern "C" Q_DECL_EXPORT
void ritual_ZN15DomCustomWidget34clearElementPropertyspecificationsEv(
    DomCustomWidget *self) {
  self->clearElementPropertyspecifications();
}

//  QList<DomCustomWidget *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomCustomWidget *> *ritual_list_make_DomCustomWidget_ptr() {
  return new QList<DomCustomWidget *>();
}

//  void QList<DomCustomWidget *>::append(const DomCustomWidget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomCustomWidget_ptr(
    QList<DomCustomWidget *> *self,
    DomCustomWidget *element) {
  self->append(element);
}

//  qsizetype QList<DomCustomWidget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomCustomWidget_ptr(
    const QList<DomCustomWidget *> *self) {
  return self->size();
}

//  const DomCustomWidget * &QList<DomCustomWidget *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomCustomWidget *ritual_list_at_DomCustomWidget_ptr(
    const QList<DomCustomWidget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomCustomWidget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomCustomWidget_ptr(QList<DomCustomWidget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomCustomWidget::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_15DomCustomWidget10m_children(DomCustomWidget *self) {
  return self->m_children;
}

//  writes the data member uint DomCustomWidget::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget10m_children(
    DomCustomWidget *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QString DomCustomWidget::m_class
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomCustomWidget7m_class(DomCustomWidget *self) {
  return new QString(self->m_class);
}

//  writes the data member QString DomCustomWidget::m_class
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget7m_class(
    DomCustomWidget *self,
    const QString *value) {
  self->m_class = *value;
}

//  reads the data member QString DomCustomWidget::m_extends
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomCustomWidget9m_extends(DomCustomWidget *self) {
  return new QString(self->m_extends);
}

//  writes the data member QString DomCustomWidget::m_extends
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget9m_extends(
    DomCustomWidget *self,
    const QString *value) {
  self->m_extends = *value;
}

//  reads the data member DomHeader * DomCustomWidget::m_header
extern "C" Q_DECL_EXPORT
DomHeader *ritual_get_15DomCustomWidget8m_header(DomCustomWidget *self) {
  return self->m_header;
}

//  writes the data member DomHeader * DomCustomWidget::m_header
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget8m_header(
    DomCustomWidget *self,
    DomHeader *value) {
  self->m_header = value;
}

//  reads the data member DomSize * DomCustomWidget::m_sizeHint
extern "C" Q_DECL_EXPORT
DomSize *ritual_get_15DomCustomWidget10m_sizeHint(DomCustomWidget *self) {
  return self->m_sizeHint;
}

//  writes the data member DomSize * DomCustomWidget::m_sizeHint
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget10m_sizeHint(
    DomCustomWidget *self,
    DomSize *value) {
  self->m_sizeHint = value;
}

//  reads the data member QString DomCustomWidget::m_addPageMethod
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomCustomWidget15m_addPageMethod(
    DomCustomWidget *self) {
  return new QString(self->m_addPageMethod);
}

//  writes the data member QString DomCustomWidget::m_addPageMethod
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget15m_addPageMethod(
    DomCustomWidget *self,
    const QString *value) {
  self->m_addPageMethod = *value;
}

//  reads the data member int DomCustomWidget::m_container
extern "C" Q_DECL_EXPORT
int ritual_get_15DomCustomWidget11m_container(DomCustomWidget *self) {
  return self->m_container;
}

//  writes the data member int DomCustomWidget::m_container
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget11m_container(
    DomCustomWidget *self,
    int value) {
  self->m_container = value;
}

//  reads the data member QString DomCustomWidget::m_pixmap
extern "C" Q_DECL_EXPORT
QString *ritual_get_15DomCustomWidget8m_pixmap(DomCustomWidget *self) {
  return new QString(self->m_pixmap);
}

//  writes the data member QString DomCustomWidget::m_pixmap
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget8m_pixmap(
    DomCustomWidget *self,
    const QString *value) {
  self->m_pixmap = *value;
}

//  reads the data member DomSlots * DomCustomWidget::m_slots
extern "C" Q_DECL_EXPORT
DomSlots *ritual_get_15DomCustomWidget7m_slots(DomCustomWidget *self) {
  return self->m_slots;
}

//  writes the data member DomSlots * DomCustomWidget::m_slots
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget7m_slots(
    DomCustomWidget *self,
    DomSlots *value) {
  self->m_slots = value;
}

//  reads the data member DomPropertySpecifications *
//      DomCustomWidget::m_propertyspecifications
extern "C" Q_DECL_EXPORT
DomPropertySpecifications *ritual_get_15DomCustomWidget24m_propertyspecifications(
    DomCustomWidget *self) {
  return self->m_propertyspecifications;
}

//  writes the data member DomPropertySpecifications *
//      DomCustomWidget::m_propertyspecifications
extern "C" Q_DECL_EXPORT
void ritual_set_15DomCustomWidget24m_propertyspecifications(
    DomCustomWidget *self,
    DomPropertySpecifications *value) {
  self->m_propertyspecifications = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomCustomWidget, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomCustomWidget() {
  return new QMetaType(QMetaType::fromType<DomCustomWidget>());
}

//  the QMetaType of QList<DomCustomWidget *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomCustomWidget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomCustomWidget *>>());
}

//  the QMetaSequence of QList<DomCustomWidget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomCustomWidget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomCustomWidget *>>());
}
