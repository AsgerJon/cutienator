//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qkeysequence_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qkeysequence_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qkeysequence.h>
#include <QtGui/private/qkeysequence_p.h>
#include <QtGui/qpa/qplatformtheme.h>
#include <QtGui/private/qguiapplication_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qhashfunctions.h>
#ifndef QT_NO_DATASTREAM
# include <QtCore/qdatastream.h>
#endif
#include <QtCore/qvariant.h>
#if defined(Q_OS_APPLE)
#include <QtCore/private/qcore_mac_p.h>
#endif
#include <algorithm>
#include <QtCore/q20algorithm.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from src/gui/kernel/qkeysequence.cpp, line 1027, as local:qkeysequence.cpp:QModifKeyName
struct QModifKeyName {
    QModifKeyName() { }
    QModifKeyName(int q, QChar n) : qt_key(q), name(n) { }
    QModifKeyName(int q, const QString &n) : qt_key(q), name(n) { }
    int qt_key;
    QString name;
};

//  from src/gui/kernel/qkeysequence.cpp, line 1209, as local:qkeysequence.cpp:addKey
static inline void addKey(QString &str, const QString &theKey, QKeySequence::SequenceFormat format)
{
    if (!str.isEmpty()) {
        if (format == QKeySequence::NativeText) {
            //: Key separator in shortcut string
            str += QCoreApplication::translate("QShortcut", "+");
        } else {
            str += u'+';
        }
    }

    str += theKey;
}

//  from src/gui/kernel/qkeysequence.cpp, line 1223, as _ZN19QKeySequencePrivate12encodeStringE15QKeyCombinationN12QKeySequence14SequenceFormatE
#if defined(Q_OS_LINUX)
inline QString QKeySequencePrivate::encodeString(QKeyCombination keyCombination, QKeySequence::SequenceFormat format)
{
    bool nativeText = (format == QKeySequence::NativeText);
    QString s;

    const auto key = keyCombination.key();

    // Handle -1 (Invalid Key) and Qt::Key_unknown gracefully
    if (keyCombination.toCombined() == -1 || key == Qt::Key_unknown)
        return s;

    const auto modifiers = keyCombination.keyboardModifiers();

#if defined(Q_OS_APPLE)
    if (nativeText) {
        // On Apple platforms the order (by default) is Meta, Alt, Shift, Control.
        // If the AA_MacDontSwapCtrlAndMeta is enabled, then the order
        // is Ctrl, Alt, Shift, Meta. The appleSymbolForQtKey helper does this swap
        // for us, which means that we have to adjust our order here.
        // The upshot is a lot more infrastructure to keep the number of
        // if tests down and the code relatively clean.
        static constexpr int ModifierOrder[] = { Qt::META, Qt::ALT, Qt::SHIFT, Qt::CTRL, 0 };
        static constexpr int QtKeyOrder[] = { Qt::Key_Meta, Qt::Key_Alt, Qt::Key_Shift, Qt::Key_Control, 0 };
        static constexpr int DontSwapModifierOrder[] = { Qt::CTRL, Qt::ALT, Qt::SHIFT, Qt::META, 0 };
        static constexpr int DontSwapQtKeyOrder[] = { Qt::Key_Control, Qt::Key_Alt, Qt::Key_Shift, Qt::Key_Meta, 0 };
        const int *modifierOrder;
        const int *qtkeyOrder;
        if (qApp->testAttribute(Qt::AA_MacDontSwapCtrlAndMeta)) {
            modifierOrder = DontSwapModifierOrder;
            qtkeyOrder = DontSwapQtKeyOrder;
        } else {
            modifierOrder = ModifierOrder;
            qtkeyOrder = QtKeyOrder;
        }

        for (int i = 0; modifierOrder[i] != 0; ++i) {
            if (modifiers & modifierOrder[i])
                s += appleSymbolForQtKey(qtkeyOrder[i]);
        }
    } else
#endif
    {
        // On other systems the order is Meta, Control, Alt, Shift
        if (modifiers & Qt::MetaModifier)
            s = nativeText ? QCoreApplication::translate("QShortcut", "Meta") : QString::fromLatin1("Meta");
        if (modifiers & Qt::ControlModifier)
            addKey(s, nativeText ? QCoreApplication::translate("QShortcut", "Ctrl") : QString::fromLatin1("Ctrl"), format);
        if (modifiers & Qt::AltModifier)
            addKey(s, nativeText ? QCoreApplication::translate("QShortcut", "Alt") : QString::fromLatin1("Alt"), format);
        if (modifiers & Qt::ShiftModifier)
            addKey(s, nativeText ? QCoreApplication::translate("QShortcut", "Shift") : QString::fromLatin1("Shift"), format);
    }
    if (modifiers & Qt::KeypadModifier)
        addKey(s, nativeText ? QCoreApplication::translate("QShortcut", "Num") : QString::fromLatin1("Num"), format);

    QString keyName = QKeySequencePrivate::keyName(key, format);

#if defined(Q_OS_APPLE)
    if (nativeText)
        s += keyName;
    else
#endif
    addKey(s, keyName, format);
    return s;
}
#endif  // defined(Q_OS_LINUX)
//  -----------------------------------------------------------------------

//  QKeySequencePrivate::QKeySequencePrivate()
extern "C" Q_DECL_EXPORT
QKeySequencePrivate *ritual_ZN19QKeySequencePrivateC1Ev() {
  return new QKeySequencePrivate();
}

//  QKeySequencePrivate::QKeySequencePrivate(const QKeySequencePrivate &copy)
extern "C" Q_DECL_EXPORT
QKeySequencePrivate *ritual_ZN19QKeySequencePrivateC1ERKS_(
    const QKeySequencePrivate *copy) {
  return new QKeySequencePrivate(*copy);
}

//  QString QKeySequencePrivate::keyName(Qt::Key key,
//      QKeySequence::SequenceFormat format)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QKeySequencePrivate7keyNameEN2Qt3KeyEN12QKeySequence14SequenceFormatE(
    Qt::Key key,
    QKeySequence::SequenceFormat format) {
  return new QString(QKeySequencePrivate::keyName(key, format));
}

//  QKeySequencePrivate::~QKeySequencePrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QKeySequencePrivateD1Ev(QKeySequencePrivate *self) {
  delete self;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtCore/qatomic.h>

//  reads the data member QAtomicInt QKeySequencePrivate::ref
extern "C" Q_DECL_EXPORT
QAtomicInt *ritual_get_19QKeySequencePrivate3ref(QKeySequencePrivate *self) {
  return &self->ref;
}

//  writes the data member QAtomicInt QKeySequencePrivate::ref
extern "C" Q_DECL_EXPORT
void ritual_set_19QKeySequencePrivate3ref(
    QKeySequencePrivate *self,
    const QAtomicInt *value) {
  self->ref = *value;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qnamespace.h>

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)

#if defined(Q_OS_LINUX)
//  QString QKeySequencePrivate::encodeString(QKeyCombination keyCombination,
//      QKeySequence::SequenceFormat format)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN19QKeySequencePrivate12encodeStringE15QKeyCombinationN12QKeySequence14SequenceFormatE(
    const QKeyCombination *keyCombination,
    QKeySequence::SequenceFormat format) {
  return new QString(
      QKeySequencePrivate::encodeString(
          *keyCombination,
          format));
}
#endif  // defined(Q_OS_LINUX)

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)

//  the QMetaType of QKeySequencePrivate, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QKeySequencePrivate() {
  return new QMetaType(QMetaType::fromType<QKeySequencePrivate>());
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)
