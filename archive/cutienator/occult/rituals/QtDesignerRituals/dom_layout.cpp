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

//  DomLayout::DomLayout()
extern "C" Q_DECL_EXPORT
DomLayout *ritual_ZN9DomLayoutC1Ev() {
  return new DomLayout();
}

//  DomLayout::~DomLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayoutD1Ev(DomLayout *self) {
  delete self;
}

//  void DomLayout::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout4readER16QXmlStreamReader(
    DomLayout *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomLayout::write(QXmlStreamWriter &writer, const QString &tagName)
//      const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9DomLayout5writeER16QXmlStreamWriterRK7QString(
    const DomLayout *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  bool DomLayout::hasAttributeClass() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout17hasAttributeClassEv(const DomLayout *self) {
  return self->hasAttributeClass();
}

//  QString DomLayout::attributeClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout14attributeClassEv(const DomLayout *self) {
  return new QString(self->attributeClass());
}

//  void DomLayout::setAttributeClass(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout17setAttributeClassERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeClass(*a);
}

//  void DomLayout::clearAttributeClass()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout19clearAttributeClassEv(DomLayout *self) {
  self->clearAttributeClass();
}

//  bool DomLayout::hasAttributeName() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout16hasAttributeNameEv(const DomLayout *self) {
  return self->hasAttributeName();
}

//  QString DomLayout::attributeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout13attributeNameEv(const DomLayout *self) {
  return new QString(self->attributeName());
}

//  void DomLayout::setAttributeName(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout16setAttributeNameERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeName(*a);
}

//  void DomLayout::clearAttributeName()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout18clearAttributeNameEv(DomLayout *self) {
  self->clearAttributeName();
}

//  bool DomLayout::hasAttributeStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout19hasAttributeStretchEv(const DomLayout *self) {
  return self->hasAttributeStretch();
}

//  QString DomLayout::attributeStretch() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout16attributeStretchEv(const DomLayout *self) {
  return new QString(self->attributeStretch());
}

//  void DomLayout::setAttributeStretch(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout19setAttributeStretchERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeStretch(*a);
}

//  void DomLayout::clearAttributeStretch()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout21clearAttributeStretchEv(DomLayout *self) {
  self->clearAttributeStretch();
}

//  bool DomLayout::hasAttributeRowStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout22hasAttributeRowStretchEv(const DomLayout *self) {
  return self->hasAttributeRowStretch();
}

//  QString DomLayout::attributeRowStretch() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout19attributeRowStretchEv(const DomLayout *self) {
  return new QString(self->attributeRowStretch());
}

//  void DomLayout::setAttributeRowStretch(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout22setAttributeRowStretchERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeRowStretch(*a);
}

//  void DomLayout::clearAttributeRowStretch()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout24clearAttributeRowStretchEv(DomLayout *self) {
  self->clearAttributeRowStretch();
}

//  bool DomLayout::hasAttributeColumnStretch() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout25hasAttributeColumnStretchEv(
    const DomLayout *self) {
  return self->hasAttributeColumnStretch();
}

//  QString DomLayout::attributeColumnStretch() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout22attributeColumnStretchEv(
    const DomLayout *self) {
  return new QString(self->attributeColumnStretch());
}

//  void DomLayout::setAttributeColumnStretch(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout25setAttributeColumnStretchERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeColumnStretch(*a);
}

//  void DomLayout::clearAttributeColumnStretch()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout27clearAttributeColumnStretchEv(DomLayout *self) {
  self->clearAttributeColumnStretch();
}

//  bool DomLayout::hasAttributeRowMinimumHeight() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout28hasAttributeRowMinimumHeightEv(
    const DomLayout *self) {
  return self->hasAttributeRowMinimumHeight();
}

//  QString DomLayout::attributeRowMinimumHeight() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout25attributeRowMinimumHeightEv(
    const DomLayout *self) {
  return new QString(self->attributeRowMinimumHeight());
}

//  void DomLayout::setAttributeRowMinimumHeight(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout28setAttributeRowMinimumHeightERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeRowMinimumHeight(*a);
}

//  void DomLayout::clearAttributeRowMinimumHeight()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout30clearAttributeRowMinimumHeightEv(DomLayout *self) {
  self->clearAttributeRowMinimumHeight();
}

//  bool DomLayout::hasAttributeColumnMinimumWidth() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9DomLayout30hasAttributeColumnMinimumWidthEv(
    const DomLayout *self) {
  return self->hasAttributeColumnMinimumWidth();
}

//  QString DomLayout::attributeColumnMinimumWidth() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK9DomLayout27attributeColumnMinimumWidthEv(
    const DomLayout *self) {
  return new QString(self->attributeColumnMinimumWidth());
}

//  void DomLayout::setAttributeColumnMinimumWidth(const QString &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout30setAttributeColumnMinimumWidthERK7QString(
    DomLayout *self,
    const QString *a) {
  self->setAttributeColumnMinimumWidth(*a);
}

//  void DomLayout::clearAttributeColumnMinimumWidth()
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout32clearAttributeColumnMinimumWidthEv(
    DomLayout *self) {
  self->clearAttributeColumnMinimumWidth();
}

//  QList<DomProperty *> DomLayout::elementProperty() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK9DomLayout15elementPropertyEv(
    const DomLayout *self) {
  return new QList<DomProperty *>(self->elementProperty());
}

//  void DomLayout::setElementProperty(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout18setElementPropertyERK5QListIP11DomPropertyE(
    DomLayout *self,
    const QList<DomProperty *> *a) {
  self->setElementProperty(*a);
}

//  QList<DomProperty *> DomLayout::elementAttribute() const
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_ZNK9DomLayout16elementAttributeEv(
    const DomLayout *self) {
  return new QList<DomProperty *>(self->elementAttribute());
}

//  void DomLayout::setElementAttribute(const QList<DomProperty *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout19setElementAttributeERK5QListIP11DomPropertyE(
    DomLayout *self,
    const QList<DomProperty *> *a) {
  self->setElementAttribute(*a);
}

//  QList<DomLayoutItem *> DomLayout::elementItem() const
extern "C" Q_DECL_EXPORT
QList<DomLayoutItem *> *ritual_ZNK9DomLayout11elementItemEv(
    const DomLayout *self) {
  return new QList<DomLayoutItem *>(self->elementItem());
}

//  void DomLayout::setElementItem(const QList<DomLayoutItem *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN9DomLayout14setElementItemERK5QListIP13DomLayoutItemE(
    DomLayout *self,
    const QList<DomLayoutItem *> *a) {
  self->setElementItem(*a);
}

//  QList<DomLayout *>::QList()
extern "C" Q_DECL_EXPORT
QList<DomLayout *> *ritual_list_make_DomLayout_ptr() {
  return new QList<DomLayout *>();
}

//  void QList<DomLayout *>::append(const DomLayout * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_DomLayout_ptr(
    QList<DomLayout *> *self,
    DomLayout *element) {
  self->append(element);
}

//  qsizetype QList<DomLayout *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_DomLayout_ptr(const QList<DomLayout *> *self) {
  return self->size();
}

//  const DomLayout * &QList<DomLayout *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
DomLayout *ritual_list_at_DomLayout_ptr(
    const QList<DomLayout *> *self,
    long long index) {
  return self->at(index);
}

//  QList<DomLayout *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_DomLayout_ptr(QList<DomLayout *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QString DomLayout::m_attr_class
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout12m_attr_class(DomLayout *self) {
  return new QString(self->m_attr_class);
}

//  writes the data member QString DomLayout::m_attr_class
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout12m_attr_class(
    DomLayout *self,
    const QString *value) {
  self->m_attr_class = *value;
}

//  reads the data member bool DomLayout::m_has_attr_class
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout16m_has_attr_class(DomLayout *self) {
  return self->m_has_attr_class;
}

//  writes the data member bool DomLayout::m_has_attr_class
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout16m_has_attr_class(DomLayout *self, bool value) {
  self->m_has_attr_class = value;
}

//  reads the data member QString DomLayout::m_attr_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout11m_attr_name(DomLayout *self) {
  return new QString(self->m_attr_name);
}

//  writes the data member QString DomLayout::m_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout11m_attr_name(
    DomLayout *self,
    const QString *value) {
  self->m_attr_name = *value;
}

//  reads the data member bool DomLayout::m_has_attr_name
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout15m_has_attr_name(DomLayout *self) {
  return self->m_has_attr_name;
}

//  writes the data member bool DomLayout::m_has_attr_name
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout15m_has_attr_name(DomLayout *self, bool value) {
  self->m_has_attr_name = value;
}

//  reads the data member QString DomLayout::m_attr_stretch
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout14m_attr_stretch(DomLayout *self) {
  return new QString(self->m_attr_stretch);
}

//  writes the data member QString DomLayout::m_attr_stretch
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout14m_attr_stretch(
    DomLayout *self,
    const QString *value) {
  self->m_attr_stretch = *value;
}

//  reads the data member bool DomLayout::m_has_attr_stretch
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout18m_has_attr_stretch(DomLayout *self) {
  return self->m_has_attr_stretch;
}

//  writes the data member bool DomLayout::m_has_attr_stretch
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout18m_has_attr_stretch(DomLayout *self, bool value) {
  self->m_has_attr_stretch = value;
}

//  reads the data member QString DomLayout::m_attr_rowStretch
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout17m_attr_rowStretch(DomLayout *self) {
  return new QString(self->m_attr_rowStretch);
}

//  writes the data member QString DomLayout::m_attr_rowStretch
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout17m_attr_rowStretch(
    DomLayout *self,
    const QString *value) {
  self->m_attr_rowStretch = *value;
}

//  reads the data member bool DomLayout::m_has_attr_rowStretch
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout21m_has_attr_rowStretch(DomLayout *self) {
  return self->m_has_attr_rowStretch;
}

//  writes the data member bool DomLayout::m_has_attr_rowStretch
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout21m_has_attr_rowStretch(
    DomLayout *self,
    bool value) {
  self->m_has_attr_rowStretch = value;
}

//  reads the data member QString DomLayout::m_attr_columnStretch
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout20m_attr_columnStretch(DomLayout *self) {
  return new QString(self->m_attr_columnStretch);
}

//  writes the data member QString DomLayout::m_attr_columnStretch
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout20m_attr_columnStretch(
    DomLayout *self,
    const QString *value) {
  self->m_attr_columnStretch = *value;
}

//  reads the data member bool DomLayout::m_has_attr_columnStretch
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout24m_has_attr_columnStretch(DomLayout *self) {
  return self->m_has_attr_columnStretch;
}

//  writes the data member bool DomLayout::m_has_attr_columnStretch
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout24m_has_attr_columnStretch(
    DomLayout *self,
    bool value) {
  self->m_has_attr_columnStretch = value;
}

//  reads the data member QString DomLayout::m_attr_rowMinimumHeight
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout23m_attr_rowMinimumHeight(DomLayout *self) {
  return new QString(self->m_attr_rowMinimumHeight);
}

//  writes the data member QString DomLayout::m_attr_rowMinimumHeight
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout23m_attr_rowMinimumHeight(
    DomLayout *self,
    const QString *value) {
  self->m_attr_rowMinimumHeight = *value;
}

//  reads the data member bool DomLayout::m_has_attr_rowMinimumHeight
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout27m_has_attr_rowMinimumHeight(DomLayout *self) {
  return self->m_has_attr_rowMinimumHeight;
}

//  writes the data member bool DomLayout::m_has_attr_rowMinimumHeight
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout27m_has_attr_rowMinimumHeight(
    DomLayout *self,
    bool value) {
  self->m_has_attr_rowMinimumHeight = value;
}

//  reads the data member QString DomLayout::m_attr_columnMinimumWidth
extern "C" Q_DECL_EXPORT
QString *ritual_get_9DomLayout25m_attr_columnMinimumWidth(DomLayout *self) {
  return new QString(self->m_attr_columnMinimumWidth);
}

//  writes the data member QString DomLayout::m_attr_columnMinimumWidth
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout25m_attr_columnMinimumWidth(
    DomLayout *self,
    const QString *value) {
  self->m_attr_columnMinimumWidth = *value;
}

//  reads the data member bool DomLayout::m_has_attr_columnMinimumWidth
extern "C" Q_DECL_EXPORT
bool ritual_get_9DomLayout29m_has_attr_columnMinimumWidth(DomLayout *self) {
  return self->m_has_attr_columnMinimumWidth;
}

//  writes the data member bool DomLayout::m_has_attr_columnMinimumWidth
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout29m_has_attr_columnMinimumWidth(
    DomLayout *self,
    bool value) {
  self->m_has_attr_columnMinimumWidth = value;
}

//  reads the data member uint DomLayout::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_9DomLayout10m_children(DomLayout *self) {
  return self->m_children;
}

//  writes the data member uint DomLayout::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout10m_children(DomLayout *self, uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomProperty *> DomLayout::m_property
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_9DomLayout10m_property(DomLayout *self) {
  return &self->m_property;
}

//  writes the data member QList<DomProperty *> DomLayout::m_property
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout10m_property(
    DomLayout *self,
    const QList<DomProperty *> *value) {
  self->m_property = *value;
}

//  reads the data member QList<DomProperty *> DomLayout::m_attribute
extern "C" Q_DECL_EXPORT
QList<DomProperty *> *ritual_get_9DomLayout11m_attribute(DomLayout *self) {
  return &self->m_attribute;
}

//  writes the data member QList<DomProperty *> DomLayout::m_attribute
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout11m_attribute(
    DomLayout *self,
    const QList<DomProperty *> *value) {
  self->m_attribute = *value;
}

//  reads the data member QList<DomLayoutItem *> DomLayout::m_item
extern "C" Q_DECL_EXPORT
QList<DomLayoutItem *> *ritual_get_9DomLayout6m_item(DomLayout *self) {
  return &self->m_item;
}

//  writes the data member QList<DomLayoutItem *> DomLayout::m_item
extern "C" Q_DECL_EXPORT
void ritual_set_9DomLayout6m_item(
    DomLayout *self,
    const QList<DomLayoutItem *> *value) {
  self->m_item = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomLayout, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomLayout() {
  return new QMetaType(QMetaType::fromType<DomLayout>());
}

//  the QMetaType of QList<DomLayout *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_DomLayout_ptr() {
  return new QMetaType(QMetaType::fromType<QList<DomLayout *>>());
}

//  the QMetaSequence of QList<DomLayout *>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_DomLayout_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<DomLayout *>>());
}
