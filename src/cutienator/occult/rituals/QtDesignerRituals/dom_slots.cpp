//  Written by hand on 2026-12-21 by tmp/keep/eldritch/dom/dom_script.py
//  (his word "script"): the rituals of DomSlots, a class of Qt
//  Designer's private header 'ui4_p.h', which QFormBuilder hands to
//  a program; see bin/dev_tooling/by_hand.txt.
#include <QtCore/qlist.h>
#include <QtCore/qstring.h>
#include <QtCore/qstringlist.h>
#include <QtCore/qxmlstream.h>
#include <QtDesigner/private/ui4_p.h>

//  DomSlots::DomSlots()
extern "C" Q_DECL_EXPORT
DomSlots *ritual_cute_dom_slots_new() {
  return new DomSlots();
}

//  DomSlots::~DomSlots()
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_slots_delete(DomSlots *self) {
  delete self;
}

//  void DomSlots::read(QXmlStreamReader &reader)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_slots_read(DomSlots *self, QXmlStreamReader *reader) {
  self->read(*reader);
}

//  void DomSlots::write(QXmlStreamWriter &writer, const QString &tagName = QString()) const
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_slots_write(
    const DomSlots *self,
    QXmlStreamWriter *writer,
    const QString *tagName) {
  self->write(*writer, *tagName);
}

//  QStringList DomSlots::elementSignal() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_dom_slots_elementSignal(const DomSlots *self) {
  return new QStringList(self->elementSignal());
}

//  void DomSlots::setElementSignal(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_slots_setElementSignal(
    DomSlots *self,
    const QStringList *a) {
  self->setElementSignal(*a);
}

//  QStringList DomSlots::elementSlot() const
extern "C" Q_DECL_EXPORT
QStringList *ritual_cute_dom_slots_elementSlot(const DomSlots *self) {
  return new QStringList(self->elementSlot());
}

//  void DomSlots::setElementSlot(const QStringList &a)
extern "C" Q_DECL_EXPORT
void ritual_cute_dom_slots_setElementSlot(
    DomSlots *self,
    const QStringList *a) {
  self->setElementSlot(*a);
}
