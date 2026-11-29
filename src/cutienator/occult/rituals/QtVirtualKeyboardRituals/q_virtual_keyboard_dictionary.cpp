//  Written by dev_tooling.RitualGenerator from the records of
//  QtVirtualKeyboard/qvirtualkeyboarddictionary.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtVirtualKeyboard/QtVirtualKeyboard>
#include <QtVirtualKeyboard/qvirtualkeyboarddictionary.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  const QMetaObject *QVirtualKeyboardDictionary::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK26QVirtualKeyboardDictionary10metaObjectEv(
    const QVirtualKeyboardDictionary *self) {
  return self->metaObject();
}

//  void *QVirtualKeyboardDictionary::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN26QVirtualKeyboardDictionary11qt_metacastEPKc(
    QVirtualKeyboardDictionary *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QVirtualKeyboardDictionary::qt_metacall(QMetaObject::Call a0, int a1,
//      void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN26QVirtualKeyboardDictionary11qt_metacallEN11QMetaObject4CallEiPPv(
    QVirtualKeyboardDictionary *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QVirtualKeyboardDictionary::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN26QVirtualKeyboardDictionary2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QVirtualKeyboardDictionary::tr(s, c, n));
}

//  QVirtualKeyboardDictionary::QVirtualKeyboardDictionary(const QString
//      &name, QObject *parent)
extern "C" Q_DECL_EXPORT
QVirtualKeyboardDictionary *ritual_ZN26QVirtualKeyboardDictionaryC1ERK7QStringP7QObject(
    const QString *name,
    QObject *parent) {
  return new QVirtualKeyboardDictionary(*name, parent);
}

//  QString QVirtualKeyboardDictionary::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK26QVirtualKeyboardDictionary4nameEv(
    const QVirtualKeyboardDictionary *self) {
  return new QString(self->name());
}

//  QStringList QVirtualKeyboardDictionary::contents() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK26QVirtualKeyboardDictionary8contentsEv(
    const QVirtualKeyboardDictionary *self) {
  return new QList<QString>(self->contents());
}

//  void QVirtualKeyboardDictionary::setContents(const QStringList &contents)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QVirtualKeyboardDictionary11setContentsERK5QListI7QStringE(
    QVirtualKeyboardDictionary *self,
    const QList<QString> *contents) {
  self->setContents(*contents);
}

//  void QVirtualKeyboardDictionary::resetContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QVirtualKeyboardDictionary13resetContentsEv(
    QVirtualKeyboardDictionary *self) {
  self->resetContents();
}

//  void QVirtualKeyboardDictionary::contentsChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QVirtualKeyboardDictionary15contentsChangedEv(
    QVirtualKeyboardDictionary *self) {
  self->contentsChanged();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const QString QVirtualKeyboardDictionary::_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_26QVirtualKeyboardDictionary5_name(
    QVirtualKeyboardDictionary *self) {
  return new QString(self->_name);
}

//  reads the data member QStringList QVirtualKeyboardDictionary::_wordList
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_26QVirtualKeyboardDictionary9_wordList(
    QVirtualKeyboardDictionary *self) {
  return &self->_wordList;
}

//  writes the data member QStringList QVirtualKeyboardDictionary::_wordList
extern "C" Q_DECL_EXPORT
void ritual_set_26QVirtualKeyboardDictionary9_wordList(
    QVirtualKeyboardDictionary *self,
    const QList<QString> *value) {
  self->_wordList = *value;
}
