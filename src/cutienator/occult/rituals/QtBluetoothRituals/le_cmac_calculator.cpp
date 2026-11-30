//  Written by dev_tooling.RitualGenerator from the records of
//  QtBluetooth/6.12.0/QtBluetooth/private/lecmaccalculator_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: the whole file stands under
//  'QT_CONFIG(bluez_le)', the condition Qt builds 'lecmaccalculator.cpp'
//  under, whose code and Linux headers it takes. Kept as it is when the
//  generator runs again.
#include <QtBluetooth/6.12.0/QtBluetooth/private/qtbluetoothglobal_p.h>
#if QT_CONFIG(bluez_le)
#include <QtBluetooth/QtBluetooth>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/6.12.0/QtBluetooth/private/lecmaccalculator_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtBluetooth/private/lecmaccalculator_p.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qloggingcategory.h>
#include <QtCore/private/qcore_unix_p.h>
#include <cstring>
#include <sys/socket.h>
#include <sys/types.h>
#include <unistd.h>
#ifdef CONFIG_LINUX_CRYPTO_API
#include <linux/if_alg.h>
#endif
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtconnectivity/src/bluetooth/lecmaccalculator.cpp, line 49, as _ZN16LeCmacCalculatorD1Ev
inline LeCmacCalculator::~LeCmacCalculator()
{
    if (m_baseSocket != -1)
        close(m_baseSocket);
}
//  -----------------------------------------------------------------------

//  LeCmacCalculator::~LeCmacCalculator()
extern "C" Q_DECL_EXPORT
void ritual_ZN16LeCmacCalculatorD1Ev(LeCmacCalculator *self) {
  delete self;
}

#endif  // QT_CONFIG(bluez_le)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(bluez_le)
//  LeCmacCalculator::LeCmacCalculator(const LeCmacCalculator &other)
extern "C" Q_DECL_EXPORT
LeCmacCalculator *ritual_ZN16LeCmacCalculatorC1ERKS_(
    const LeCmacCalculator *other) {
  return new LeCmacCalculator(*other);
}

//  reads the data member int LeCmacCalculator::m_baseSocket
extern "C" Q_DECL_EXPORT
int ritual_get_16LeCmacCalculator12m_baseSocket(LeCmacCalculator *self) {
  return self->m_baseSocket;
}

//  writes the data member int LeCmacCalculator::m_baseSocket
extern "C" Q_DECL_EXPORT
void ritual_set_16LeCmacCalculator12m_baseSocket(
    LeCmacCalculator *self,
    int value) {
  self->m_baseSocket = value;
}

#endif  // QT_CONFIG(bluez_le)
