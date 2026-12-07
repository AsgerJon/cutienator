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

//  DomCustomWidgets::DomCustomWidgets()
extern "C" Q_DECL_EXPORT
DomCustomWidgets *ritual_ZN16DomCustomWidgetsC1Ev() {
  return new DomCustomWidgets();
}

//  DomCustomWidgets::~DomCustomWidgets()
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomCustomWidgetsD1Ev(DomCustomWidgets *self) {
  delete self;
}

//  void DomCustomWidgets::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomCustomWidgets4readER16QXmlStreamReader(
    DomCustomWidgets *self,
    QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomCustomWidgets::write(QXmlStreamWriter &writer, const QString
//      &tagName) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK16DomCustomWidgets5writeER16QXmlStreamWriterRK7QString(
    const DomCustomWidgets *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QList<DomCustomWidget *> DomCustomWidgets::elementCustomWidget() const
extern "C" Q_DECL_EXPORT
QList<DomCustomWidget *> *ritual_ZNK16DomCustomWidgets19elementCustomWidgetEv(
    const DomCustomWidgets *self) {
  return new QList<DomCustomWidget *>(self->elementCustomWidget());
}

//  void DomCustomWidgets::setElementCustomWidget(const QList<DomCustomWidget
//      *> &a)
extern "C" Q_DECL_EXPORT
void ritual_ZN16DomCustomWidgets22setElementCustomWidgetERK5QListIP15DomCustomWidgetE(
    DomCustomWidgets *self,
    const QList<DomCustomWidget *> *a) {
  self->setElementCustomWidget(*a);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member uint DomCustomWidgets::m_children
extern "C" Q_DECL_EXPORT
uint ritual_get_16DomCustomWidgets10m_children(DomCustomWidgets *self) {
  return self->m_children;
}

//  writes the data member uint DomCustomWidgets::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_16DomCustomWidgets10m_children(
    DomCustomWidgets *self,
    uint value) {
  self->m_children = value;
}

//  reads the data member QList<DomCustomWidget *>
//      DomCustomWidgets::m_customWidget
extern "C" Q_DECL_EXPORT
QList<DomCustomWidget *> *ritual_get_16DomCustomWidgets14m_customWidget(
    DomCustomWidgets *self) {
  return &self->m_customWidget;
}

//  writes the data member QList<DomCustomWidget *>
//      DomCustomWidgets::m_customWidget
extern "C" Q_DECL_EXPORT
void ritual_set_16DomCustomWidgets14m_customWidget(
    DomCustomWidgets *self,
    const QList<DomCustomWidget *> *value) {
  self->m_customWidget = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of DomCustomWidgets, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_DomCustomWidgets() {
  return new QMetaType(QMetaType::fromType<DomCustomWidgets>());
}
